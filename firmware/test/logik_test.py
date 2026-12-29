"""Prüft die Tor-Logik der echten Firmware am PC (PC-Version aus pc_firmware.py, Simulation eingeschaltet).

Aufruf:  python3 logik_test.py <Programmdatei der PC-Version> [Ordner für Bildschirmfotos]
Braucht: aioesphomeapi (kommt mit ESPHome), für den Touch-Test Xvfb, xdotool und ImageMagick (DISPLAY gesetzt).
Dauert etwa 11 Minuten, weil das simulierte Tor in Echtzeit fährt.
"""
import asyncio
import os
import subprocess
import sys
import time

from aioesphomeapi import APIClient

PROG = sys.argv[1]
FOTO = sys.argv[2] if len(sys.argv) > 2 else None
ergebnis = []
O_FAHRT, O_BLINK = "Torfahrt am Gehäuse", "Warnblinken am Gehäuse"


class Geraet:
    def __init__(self):
        self.api = APIClient("127.0.0.1", 6053, None)
        self.wert, self.key, self.info, self.ereignis, self.verlauf = {}, {}, {}, [], []

    async def start(self):
        for _ in range(40):
            try:
                await self.api.connect(login=False)
                break
            except Exception:
                await asyncio.sleep(0.25)
        ents, _ = await self.api.list_entities_services()
        for e in ents:
            self.key[(e.key, getattr(e, "device_id", 0))] = e.name
            self.info[e.name] = e
        self.api.subscribe_states(self._neu)
        await asyncio.sleep(1)

    def _neu(self, s):
        n = self.key.get((s.key, getattr(s, "device_id", 0)))
        if hasattr(s, "event_type"):
            self.ereignis.append(s.event_type)
            return
        v = s.position if hasattr(s, "position") else getattr(s, "state", None)
        self.wert[n] = v
        self.verlauf.append((time.time(), n, v))

    def _k(self, n):
        e = self.info[n]
        return dict(key=e.key, device_id=getattr(e, "device_id", 0))

    def schalter(self, n, v): self.api.switch_command(state=v, **self._k(n))
    def taste(self, n): self.api.button_command(**self._k(n))
    def zahl(self, n, v): self.api.number_command(state=v, **self._k(n))
    def licht(self, n, v): self.api.light_command(state=v, **self._k(n))

    def tor(self, was):
        k = self._k("Garagentor")
        if was == "stopp": self.api.cover_command(stop=True, **k)
        else: self.api.cover_command(position=1.0 if was == "auf" else 0.0, **k)

    async def warte(self, n, soll, s):
        t = time.time()
        while time.time() - t < s:
            if self.wert.get(n) == soll: return True
            await asyncio.sleep(0.05)
        return False

    def stati(self, seit): return [v for t, n, v in self.verlauf if n == "Torstatus" and t >= seit]


def pruefe(name, ok, zusatz=""):
    ergebnis.append(ok)
    print(("OK     " if ok else "FEHLER ") + name + (f"  [{zusatz}]" if zusatz else ""), flush=True)


async def main():
    g = Geraet()
    await g.start()
    S = "Torstatus"

    # --- echte Betriebsart: Relais schaltet, ein wackelnder Kontakt gilt nicht als Fahrt
    g.schalter("HW reed_closed", True); await g.warte(S, "geschlossen", 4)
    g.tor("auf"); ok = await g.warte("HW relay_impuls", True, 2)
    pruefe("Betrieb: Auf schaltet das Impuls-Relais", ok)
    g.schalter("HW motor", True); g.schalter("HW reed_closed", False); await asyncio.sleep(2)
    g.schalter("HW reed_open", True); g.schalter("HW motor", False); await g.warte(S, "offen", 5); await asyncio.sleep(5)
    g.schalter("HW reed_open", False); await asyncio.sleep(2)
    pruefe("Betrieb: Reed fällt ab, Antrieb steht -> nicht „schliesst“", g.wert[S] == "teilweise offen", g.wert[S])
    g.schalter("HW reed_open", True); await asyncio.sleep(1)

    # --- Simulation
    g.schalter("Simulation", True); await asyncio.sleep(1.5)
    g.verlauf.clear()
    pruefe("Sim: startet mit geschlossenem Tor", await g.warte(S, "geschlossen", 3), g.wert[S])
    g.tor("auf"); pruefe("Sim: Tor öffnet ganz", await g.warte(S, "offen", 20))
    await asyncio.sleep(2)

    t = time.time(); g.tor("zu"); await g.warte(S, "schliesst", 7); await asyncio.sleep(4)
    g.schalter("Sim Lichtschranke belegt", True); ok = await g.warte(S, "öffnet", 5)
    if FOTO: await asyncio.sleep(.5); foto("hindernis")
    g.schalter("Sim Lichtschranke belegt", False); await asyncio.sleep(1)
    t2 = time.time(); g.schalter("Sim Lichtschranke belegt", True); await asyncio.sleep(1); g.schalter("Sim Lichtschranke belegt", False)
    ok2 = await g.warte(S, "offen", 20)
    pruefe("Hindernis: Tor öffnet wieder", ok and "hindernis" in g.ereignis)
    pruefe("Hindernis: zweite Unterbrechung beim Öffnen ändert nichts", ok2 and "schliesst" not in g.stati(t2), str(g.stati(t2)))

    n = len(g.ereignis); await asyncio.sleep(2); g.tor("zu"); await g.warte(S, "schliesst", 7); await asyncio.sleep(3)
    g.schalter("Sim Laser-Ausfall", True); ok = await g.warte(S, "öffnet", 5); ok = ok and await g.warte(S, "offen", 20)
    pruefe("Laser fällt beim Schliessen aus: Tor öffnet wieder", ok and "laser_ausfall" in g.ereignis[n:])
    await asyncio.sleep(4); g.tor("zu"); await asyncio.sleep(6)
    pruefe("Laser defekt: Schliessen per Taste/App gesperrt", g.wert[S] == "offen", g.wert[S])
    g.taste("Sim Funksender"); pruefe("Laser defekt: Funksender kann trotzdem schliessen", await g.warte(S, "geschlossen", 22), g.wert[S])
    g.schalter("Sim Laser-Ausfall", False); await asyncio.sleep(3)

    g.tor("auf"); await asyncio.sleep(6); g.tor("stopp"); await asyncio.sleep(.7); ok = await g.warte(S, "teilweise offen", 3)
    pruefe("Stopp hält an", ok, g.wert[S])
    t = time.time(); g.tor("auf"); pruefe("Nach Stopp nochmals Auf: öffnet (nicht zu)", await g.warte(S, "offen", 25), str(g.stati(t)))
    await asyncio.sleep(2); g.tor("zu"); await g.warte(S, "schliesst", 7); await asyncio.sleep(5); g.tor("stopp"); await asyncio.sleep(3)
    t = time.time(); g.tor("zu"); pruefe("Nach Stopp nochmals Zu: schliesst (nicht auf)", await g.warte(S, "geschlossen", 30), str(g.stati(t)))

    await asyncio.sleep(2); g.tor("auf"); await g.warte(S, "offen", 20); await asyncio.sleep(3)
    g.schalter("Sim Lichtschranke belegt", True); await asyncio.sleep(1); g.taste("Sim Funksender")
    ok = await g.warte(S, "öffnet", 6); g.schalter("Sim Lichtschranke belegt", False)
    pruefe("Funksender schliesst bei schon belegter Schranke: Tor öffnet wieder", ok and await g.warte(S, "offen", 20))

    await asyncio.sleep(3); t = time.time(); g.tor("zu"); await asyncio.sleep(1.5); g.tor("stopp"); await asyncio.sleep(5)
    pruefe("Stopp während der Vorwarnung: Tor bleibt offen", g.wert[S] == "offen" and "schliesst" not in g.stati(t))
    g.tor("zu"); await g.warte(S, "schliesst", 7); pruefe("Danach schliesst es normal", await g.warte(S, "geschlossen", 20))

    # --- Torfahrt am Gehäuse-Band: eigene Option, danach kommt der Zustand von vorher zurück
    B = "LED Gehäuse"; O = "Torfahrt am Gehäuse"; effekte = []
    k = (g.info[B].key, getattr(g.info[B], "device_id", 0))
    g.api.subscribe_states(lambda s: effekte.append((s.state, s.effect)) if (s.key, getattr(s, "device_id", 0)) == k else None)
    await asyncio.sleep(3); g.schalter(O, True); g.licht(B, True); await asyncio.sleep(1.5); effekte.clear()
    g.tor("auf"); await g.warte(S, "offen", 20); await asyncio.sleep(1.5)
    pruefe("Band an, Option ein: Torfahrt läuft, danach wie vorher", effekte == [(True, "Torfahrt"), (True, "None")], str(effekte))
    g.licht(B, False); await asyncio.sleep(1.5); effekte.clear()
    g.tor("zu"); await g.warte(S, "geschlossen", 25); await asyncio.sleep(3)
    pruefe("Band aus, Option ein: Torfahrt läuft trotzdem, danach aus", (True, "Torfahrt") in effekte and effekte[-1][0] is False, str(effekte))
    g.schalter(O, False); g.licht(B, True); await asyncio.sleep(1.5); effekte.clear()
    g.tor("auf"); await g.warte(S, "offen", 20); await asyncio.sleep(1.5)
    pruefe("Band an, Option aus: Band bleibt unverändert", effekte == [], str(effekte))
    g.licht(B, False); await asyncio.sleep(1.5); effekte.clear()
    g.tor("zu"); await g.warte(S, "geschlossen", 25); await asyncio.sleep(3)
    pruefe("Band aus, Option aus: nur Warnblinken", effekte == [(True, "Warnblinken"), (False, "None")], str(effekte))
    g.tor("auf"); await g.warte(S, "offen", 20); g.schalter("Warnblinken am Gehäuse", False); await asyncio.sleep(2); effekte.clear()
    t = time.time(); g.tor("zu"); await g.warte(S, "schliesst", 8); dt = time.time() - t
    pruefe("Warnblinken aus, Warnton ein: Band bleibt aus, 4 s Vorwarnung", effekte == [] and dt > 3.5, f"{effekte} {dt:.1f} s")
    await g.warte(S, "geschlossen", 20); await asyncio.sleep(2); g.tor("auf"); await g.warte(S, "offen", 20); await asyncio.sleep(2)
    g.schalter("Warnblinken am Gehäuse", True); g.schalter("Warnton vor Schliessen", False); await asyncio.sleep(1); effekte.clear()
    t = time.time(); g.tor("zu"); await g.warte(S, "schliesst", 8); dt = time.time() - t
    pruefe("Warnblinken ein, Warnton aus: blinkt 4 s", (True, "Warnblinken") in effekte and dt > 3.5, f"{effekte} {dt:.1f} s")
    await g.warte(S, "geschlossen", 20); g.schalter("Warnton vor Schliessen", True)
    g.schalter(O, True); await asyncio.sleep(2)
    g.tor("auf"); await asyncio.sleep(5); g.licht(B, True); await g.warte(S, "offen", 20); await asyncio.sleep(2)
    pruefe("Band während der Fahrt eingeschaltet: bleibt danach an", effekte[-1] == (True, "None"), str(effekte[-3:]))
    g.licht(B, False); await asyncio.sleep(1.5); g.tor("zu"); await g.warte(S, "geschlossen", 25); await asyncio.sleep(3)

    effekte.clear(); g.taste("Sim Einparken abspielen"); ok = await g.warte("Tor ganz offen", True, 20); await asyncio.sleep(8)
    if FOTO: foto("einparken")
    ok = ok and await g.warte("Auto in Garage", True, 25)
    pruefe("Einparken durchgespielt, Auto erkannt", ok, f"Abstand {g.wert.get('Abstand Auto Rückwand')} cm")
    pruefe("Einparken: Band wechselt von Torfahrt zur Einparkanzeige", effekte == [(True, "Torfahrt"), (True, "Einparken")] or effekte == [(True, "Torfahrt"), (False, "None"), (True, "Einparken")], str(effekte))
    for _ in range(80):
        await asyncio.sleep(.5)
        if effekte[-1] == (False, "None"): break
    pruefe("Einparken: danach ist das Band wieder aus", effekte[-1] == (False, "None"), str(effekte))
    g.schalter("Sim Person", True); await asyncio.sleep(2); effekte.clear(); await asyncio.sleep(3)
    pruefe("Geparktes Auto, Person geht vorbei: Band bleibt aus", effekte == [], str(effekte))
    g.zahl("Sim Abstand Auto", 150); await asyncio.sleep(1.5); an = list(effekte)
    g.schalter("Einparken am Gehäuse", False); await asyncio.sleep(1); aus = effekte[-1]; effekte.clear()
    g.zahl("Sim Abstand Auto", 200); await asyncio.sleep(1.5)
    pruefe("Einparken-Option schaltet sofort", an == [(True, "Einparken")] and aus == (False, "None") and effekte == [], f"{an} {aus} {effekte}")
    g.schalter("Einparken am Gehäuse", True); g.schalter("Sim Person", False); await asyncio.sleep(1)

    if os.environ.get("DISPLAY"):
        await asyncio.sleep(14); g.zahl("Sim Abstand Auto", 0); await asyncio.sleep(2)
        g.licht("Display Beleuchtung", True); await asyncio.sleep(1); foto("ruhe") if FOTO else None
        g.licht("Display Beleuchtung", False); await asyncio.sleep(1)
        t = time.time(); tippen(160, 373); await asyncio.sleep(6)
        pruefe("Tipp auf dunkles Display: weckt nur", g.wert["Display Beleuchtung"] is True and "schliesst" not in g.stati(t) and g.wert[S] == "offen", g.wert[S])
        tippen(160, 373); pruefe("Zweiter Tipp: Tor fährt", await g.warte(S, "schliesst", 8), g.wert[S])
        await g.warte(S, "geschlossen", 20)
        await menue(g)

    r = [v for _, n, v in g.verlauf if n in ("HW relay_impuls", "HW relay_stop", "HW relay_aux_hw") and v]
    pruefe("Simulation: kein echtes Relais geschaltet", not r)
    g.schalter("Simulation", False); await asyncio.sleep(3)
    pruefe("Simulation aus: echtes Tor wieder angezeigt, kein Relais", g.wert[S] == "offen" and not g.wert.get("HW relay_impuls"), g.wert[S])
    if os.environ.get("DISPLAY"):
        for _ in range(3): tippen(160, 150, .09); await asyncio.sleep(.15)
        await asyncio.sleep(1)
        for x, y in ((160, 438), (160, 286), (160, 286)): tippen(x, y); await asyncio.sleep(.8)
        pruefe("Menü Gerät: zweimal tippen startet neu", "Rebooting" in open("/tmp/garage-pc.log").read())
    await g.api.disconnect()


async def menue(g):
    """Menü auf dem Display. Ausgangslage: Simulation an, Tor zu, Ruhe-Seite."""
    S = "Torstatus"

    async def tipp(x, y, bild=None, halten=0.15):
        tippen(x, y, halten)
        await asyncio.sleep(.8)
        if bild and FOTO: foto(bild)

    async def menue_auf(x=160, y=150, n=3):
        for _ in range(n): tippen(x, y, .09); await asyncio.sleep(.15)
        await asyncio.sleep(.8)

    async def oeffne(nr, bild=None):     # 3 x tippen, dann Menüpunkt 0 = Info ... 5 = Gerät
        await menue_auf()
        await tipp(160, 98 + nr * 68, bild)

    async def verlasse():
        await tipp(38, 29); await tipp(38, 29)

    t = time.time()
    for _ in range(3): await tipp(160, 150); await asyncio.sleep(.2)
    if FOTO: foto("langsam-getippt")
    await menue_auf()
    if FOTO: foto("menue")
    for i, n in enumerate(("info", "sensoren", "tor", "licht", "einparken-einstellung", "geraet")):
        await tipp(160, 98 + i * 68, "menue-" + n); await tipp(38, 29)
    await tipp(38, 29)
    pruefe("Menü: durchblättern bewegt nichts", g.wert[S] == "geschlossen" and set(g.stati(t)) <= {"geschlossen"}, str(set(g.stati(t))))

    vor = dict(g.wert); await menue_auf(160, 184, 7); await tipp(160, 98 + 2 * 68)   # 4. bis 7. Tipp zählen nicht
    w = g.wert["Lichtschranke Schwelle"]; await tipp(268, 352)
    pruefe("Menü: 7 schnelle Tipps öffnen es und verstellen nichts", all(g.wert[k] == vor[k] for k in ("Bei Laser-Ausfall wieder öffnen", "Warnton vor Schliessen", "Reaktion bei Hindernis")))
    pruefe("Menü Tor: + erhöht die Schwelle um 5 cm", g.wert["Lichtschranke Schwelle"] == w + 5, g.wert["Lichtschranke Schwelle"])
    await tipp(52, 352); pruefe("Menü Tor: - stellt zurück", g.wert["Lichtschranke Schwelle"] == w)
    await tipp(268, 352, halten=1.5); v = g.wert["Lichtschranke Schwelle"]; g.zahl("Lichtschranke Schwelle", w)
    pruefe("Menü Tor: Halten zählt weiter", v >= w + 15, v)
    await tipp(160, 184); aus = g.wert["Bei Laser-Ausfall wieder öffnen"]; await tipp(160, 184)
    pruefe("Menü Tor: Schalter aus und wieder ein", aus is False and g.wert["Bei Laser-Ausfall wieder öffnen"] is True)
    m = g.wert["Reaktion bei Hindernis"]; alle = {m}
    for _ in range(3): await tipp(160, 106); alle.add(g.wert["Reaktion bei Hindernis"])
    pruefe("Menü Tor: Reaktion durchschalten", len(alle) == 3 and g.wert["Reaktion bei Hindernis"] == m)
    await verlasse()

    F = ["Torfahrt Farbe Öffnen", "Torfahrt Farbe Schliessen", "Warnblinken Farbe"]; Y = [208, 266, 382]; vor = [g.wert[n] for n in F]
    await oeffne(3); await tipp(160, 168); ok = True
    for n, y in ((O_FAHRT, 150), (O_BLINK, 324), ("Einparken am Gehäuse", 440)):
        await tipp(160, y); ok = ok and g.wert[n] is False; await tipp(160, y); ok = ok and g.wert[n] is True
    pruefe("Menü LED-Rahmen: Torfahrt und Warnblinken schalten", ok)
    for y in Y: await tipp(160, y)
    if FOTO: foto("menue-led-rahmen")
    neu = [g.wert[n] for n in F]
    for _ in range(7):
        for y in Y: await tipp(160, y)
    pruefe("Menü LED-Rahmen: Farben wählen, laufen im Kreis", all(a != b for a, b in zip(vor, neu)) and [g.wert[n] for n in F] == vor, f"{vor} -> {neu}")
    await tipp(38, 29); await verlasse()

    await oeffne(5); await tipp(160, 286, "menue-neustart"); await asyncio.sleep(6); await tipp(160, 286)
    pruefe("Menü Gerät: einzelne Tipps starten nicht neu", p.poll() is None)
    await verlasse()

    await oeffne(2); g.licht("Display Beleuchtung", False); await asyncio.sleep(1); await tipp(268, 352)
    pruefe("Menü: Tipp auf dunkles Display verstellt nichts", g.wert["Lichtschranke Schwelle"] == w and g.wert["Display Beleuchtung"] is True)
    await tipp(268, 352); pruefe("Menü: nächster Tipp wirkt", g.wert["Lichtschranke Schwelle"] == w + 5); await tipp(52, 352)
    await verlasse()

    # Einparken: Auto steht vor dem Stopp-Punkt, Tor offen, Person da -> Anzeige bleibt, 3 x tippen führt trotzdem ins Menü
    g.tor("auf"); await g.warte(S, "offen", 20); g.schalter("Sim Person", True); g.zahl("Sim Abstand Auto", 90); await asyncio.sleep(2)
    if FOTO: foto("einparken-steht")
    await menue_auf(160, 240); await tipp(160, 98 + 4 * 68, "menue-einparken-messwert")
    w2 = g.wert["Parkanzeige Stopp"]; await tipp(268, 262); await asyncio.sleep(2)
    pruefe("Einparken: 3 x tippen öffnet das Menü, Stopp-Punkt einstellbar", g.wert["Parkanzeige Stopp"] == w2 + 5, g.wert["Parkanzeige Stopp"])
    g.zahl("Parkanzeige Stopp", w2); await verlasse(); await asyncio.sleep(1)
    if FOTO: foto("einparken-zurueck")
    g.zahl("Sim Abstand Auto", 0); g.schalter("Sim Person", False); await asyncio.sleep(3)

    # Hindernis unterbricht das Menü und danach steht die Ruhe-Seite (Tor-Taste wirkt wieder)
    await oeffne(2); g.tor("zu"); await g.warte(S, "schliesst", 7); await asyncio.sleep(3)
    g.schalter("Sim Lichtschranke belegt", True); ok = await g.warte(S, "öffnet", 5); await asyncio.sleep(.7)
    if FOTO: foto("menue-hindernis")
    ok = ok and g.wert["Hindernis-Anzeige"] is True
    g.schalter("Sim Lichtschranke belegt", False); await g.warte(S, "offen", 20); await asyncio.sleep(11)   # rote Anzeige steht 10 s
    tippen(160, 373); pruefe("Hindernis verdrängt das Menü, danach Ruhe-Seite", ok and await g.warte(S, "schliesst", 8)); await g.warte(S, "geschlossen", 20)

    await oeffne(2); await asyncio.sleep(63); tippen(160, 373)
    pruefe("Menü schliesst nach 60 s von selbst", await g.warte(S, "öffnet", 5)); await g.warte(S, "offen", 20)


def tippen(x, y, halten=0.15):
    w = subprocess.run(["xdotool", "search", "--name", "."], capture_output=True, text=True).stdout.split()[-1]
    subprocess.run(["xdotool", "mousemove", "--window", w, str(x), str(y), "sleep", "0.1", "mousedown", "1", "sleep", str(halten), "mouseup", "1"])


def foto(name):
    subprocess.run(["import", "-window", "root", f"{FOTO}/{name}.png"])


p = subprocess.Popen([PROG], stdout=open("/tmp/garage-pc.log", "w"), stderr=subprocess.STDOUT)
try:
    asyncio.run(main())
finally:
    p.kill()
print(f"{sum(ergebnis)} von {len(ergebnis)} bestanden")
sys.exit(0 if ergebnis and all(ergebnis) else 1)
