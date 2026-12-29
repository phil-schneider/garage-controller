# Garage-Controller v1.2 – Ausführliche Anleitung

> Pfade in dieser Anleitung beziehen sich auf das Hauptverzeichnis des Repos.

Steuerung für den Chamberlain ML1000EV mit Laser-Lichtschranke, Auto-Erkennung, Radar, Klima-/Lichtsensor, **3,5"/4"-Touch-Display**, 4 beleuchteten Tastern (RGB) und 2 LED-Streifen.

> **Prototyp-Status:** Platine elektrisch DRC-sauber (siehe „Stand der Prüfung“), aber **nicht physisch getestet**. Erst 5 Stück als Prototyp bestellen. Die Laser-Lichtschranke ist eine Zusatzfunktion und **keine zertifizierte Sicherheitseinrichtung**.

## Änderungen v1.1 → v1.2 (06.12.2026) – Tasterplatine entfällt

- **Taster-LEDs auf der Hauptplatine:** 4 × WS2812B-2020 (D10–D13, LCSC C52917434) mit je 100 nF (C30–C33) sitzen unter dem äusseren Flügel der vier Tastenkappen. Datenkette: U6 → R20 → D10 Tor auf → D11 Tor zu → D12 Stopp → D13 Licht → **J3 Pin 2** (Gehäuse-Band). Reihenfolge wie bisher, die Firmware bleibt unverändert.
- **Lichtschächte im Gehäuse:** Die Schalterplatte hat auf der Rückseite 4 Schächte (innen 4 × 7 mm, 18,3 mm lang). Sie führen das Licht von der LED durch ein Fenster in der Platte in die Kammer aus Führungshülse, Platte und transluzenter Kappe. Die Schächte enden 2 mm über der Platine.
- **MX-Schalter ohne Platine:** Sie rasten in die Schalterplatte ein und werden direkt verdrahtet (gemeinsame Masse + 4 Signale) an **J15, jetzt JST-XH 5** (1 = GND, 2–5 = Taste 1–4). XH 7 entfällt damit im ganzen Gerät.
- Auf der Hauptplatine verschoben, um unter den Schächten Platz zu schaffen: U7, C15, R23 (LED-2-Pegelwandler) nach rechts, F2 und C14 etwas nach links/oben, R5, C11, C12 beim ESP-Modul.
- Die Tasterplatine liegt nur noch als Referenz in `archiv/v1.1-tasterplatine/`.

## Änderungen v1.0 → v1.1

- **OLED raus, SPI-Touch-Display rein:** neuer Wannenstecker **J19 (2 × 7)** für ST7796S (SPI) + FT6336U (Touch, I²C), dimmbare Hintergrundbeleuchtung (Q5/Q6).
- **I²C-Port-Expander PCA9555 (U8, Adresse 0x20):** Taster, Reedkontakte, Reserve-Eingang J14, Radar-OUT, Status-LED und Touch-Reset laufen jetzt darüber. Dadurch sind die schnellen SPI-Pins frei geworden.
- **Beleuchtete Taster:** J15 hat jetzt 7 Pole (zusätzlich 5 V und LED-Daten) für 4 × SK6812 MINI-E am Anfang der Gehäuse-LED-Kette.
- **Erweiterung J16 jetzt 2 × 8:** 5 freie ESP-GPIOs + 6 freie Expander-Pins.
- Befestigungsloch H2 von (106,5 / 76,5) nach (99,5 / 76,5) verschoben (Platz für J15).
- Firmware: LVGL-Oberfläche (Ruhe / Einparkhilfe / Hindernis), Tasterbelegung Tor auf / Tor zu / Stopp / Licht mit Statusfarben.
- **3D-Gehäuse** als druckbare Teile (OpenSCAD-Quelle + STL), siehe „Gehäuse – druckbare Teile“.
- **Externe WLAN-Antenne:** ESP32-S3-WROOM-1U (U.FL) statt WROOM-1, Pigtail auf RP-SMA-Buchse in der linken Gehäusewand, siehe „WLAN-Antenne“. Firmware 1.1.2 mit angepasster Sendeleistung.
- **Firmware 1.1.3 / Gehäuse (01.12.2026):** VL53L1X entfällt, „Auto in Garage“ kommt vom TF-Luna 2 an der Rückwand. TF-Luna-Anschlüsse getauscht (J17 = Lichtschranke, J8 = Rückwand). Gehäuse mit fünfter Kabelverschraubung unten für die Lichtschranke. Siehe README „Kabelanschlüsse“.
- **Platinen v1.1.4 / Gehäuse (06.12.2026) – Teile vereinheitlicht:** Nur noch JST-XH im ganzen Gerät (Tasterplatine J1 = XH 7, J2 = XH 4; J13 Reed = XH 4, Pin 4 frei). Alle Schraubklemmen 3-polig (bei J1/J4/J5/J6 bleibt Pin 3 frei). BH1750 an J10, SHT40 an J12. Nur M3-Zylinderkopfschrauben (DIN 912) in zwei Längen: M3 × 8 (Platine, Seitenschrauben) und M3 × 6 (Schalterplatte, Klemmbügel), dazu 12 Ruthex-Einsätze M3 × 5,7. Ein Kabeltyp für alle Sensoren: LiYCY 4 × 0,25 (geschirmt). JLC-BOM/CPL unverändert, neue Gerber-ZIPs. Firmware unverändert.

## Ordner

| Datei | Inhalt |
|---|---|
| `firmware/garage-controller.yaml` | ESPHome-Konfiguration (Konfiguration geprüft, siehe „Stand der Prüfung“) |
| `pcb/garage-controller-v1.2.kicad_pcb` | Platine (KiCad 7/8), 110 × 80 mm, 2 Lagen |
| `pcb/garage-controller-v1.2-gerber.zip` | Fertigungsdaten für JLCPCB |
| `pcb/JLCPCB_BOM.csv`, `pcb/JLCPCB_CPL.csv` | Stückliste + Bestückungsdatei (nur SMD) |
| `pcb/Stueckliste_komplett.csv` | Alle Teile inkl. selbst zu lötender THT-Teile |
| `pcb/top.png`, `pcb/bottom.png` | Vorschau |
| `gehaeuse/garage-gehaeuse.scad` + `gehaeuse/*.stl` + `gehaeuse/garage-gehaeuse-P2S-v3.3mf` | Gehäuse (parametrisch), druckbare Teile, Bambu-Studio-Projekt, Druckanleitung `gehaeuse/DRUCKEN.md` |
| `archiv/v1.1-tasterplatine/` | entfallene Tasterplatine (nur Referenz, nicht bestellen) |
| `pcb/scripts/` | Generator (`gen_board.py`), Routing (`build.sh`, Freerouting), Fertigungsdaten (`make_outputs.py`) |

## Anschlüsse

| Ref | Funktion | Belegung |
|---|---|---|
| J1 | 12 V Eingang | 1 = +12 V, 2 = GND (Netzteil ≥ 5 A bei langen LED-Streifen) |
| J3 | LED 1 Gehäuse | 1 = +12 V (2 A abgesichert), 2 = DATA (kommt vom DOUT der 4. Taster-LED D13), 3 = GND |
| J18 | LED 2 Tor/Parkanzeige | 1 = +12 V (2 A abgesichert), 2 = DATA, 3 = GND |
| J4 | Tor Impuls | Relais-Schliesser → Chamberlain Klemme **1 + 2** |
| J5 | Tor Stopp | Relais-Öffner → Chamberlain Klemme **4 + 5** (nur wenn Test erfolgreich, sonst frei lassen) |
| J6 | Blinklicht-Eingang | Chamberlain Klemme **6 + 7**, 10–30 V, über Optokoppler (Spannung vorher messen) |
| J7 | AUX-Relais | 1 = NO, 2 = COM, 3 = NC – **max. 30 V DC / 1 A, kein 230 V!** |
| J8 | TF-Luna 2 (Rückwand, Parkposition + Auto-Erkennung) – ab FW 1.1.3, Aufdruck „TF-LUNA“ | 1 = 5 V, 2 = GND, 3 = ESP-TX → Luna-RX, 4 = ESP-RX ← Luna-TX |
| J17 | TF-Luna 1 (Lichtschranke quer) – ab FW 1.1.3, Aufdruck „TF-LUNA 2“, Kabel von unten | wie J8 |
| J9 | LD2410C Radar | 1 = 5 V, 2 = GND, 3 = ESP-TX, 4 = ESP-RX, 5 = OUT |
| J10 / J11 / J12 | I²C: BH1750 / frei (VL53L1X, falls eingebaut) / SHT40 | 1 = 3,3 V, 2 = GND, 3 = SDA, 4 = SCL |
| J13 | Reedkontakte (JST-XH 4) | 1 = GND, 2 = Tor offen, 3 = Tor zu, 4 = frei |
| J14 | Reserve-Eingang (Aufdruck „RESERVE“, JST-XH 2, unbestückt) | 1 = GND, 2 = Signal – Kontakt gegen GND, 10k Pull-up. **Kein Sensor vorgesehen**, in der Firmware als auskommentiertes Beispiel |
| J15 | 4 Taster (JST-XH 5) | 1 = GND, 2–5 = Taste 1–4 (Tor auf / Tor zu / Stopp / Licht). Drähte direkt an die MX-Schalter |
| J19 | Display (Wannenstecker 2 × 7) | 1 = 5 V, 2 = 3,3 V, 3/4 = GND, 5 = CS, 6 = DC, 7 = MOSI, 8 = SCK, 9 = LCD-RST, 10 = Backlight (geschaltet, 3,3 V), 11 = SDA, 12 = SCL, 13 = Touch-INT, 14 = Touch-RST |
| J16 | Erweiterung (Stiftleiste 2 × 8) | ungerade: 1 = 3,3 V, 3 = GPIO3, 5 = GPIO14, 7 = GPIO15, 9 = GPIO16, 11 = GPIO48, 13 = 5 V, 15 = GND · gerade: 2 = GND, 4–14 = Expander P1.2–P1.7, 16 = 3,3 V |
| J2 | USB-C | nur Flashen/Debug (versorgt den ESP auch ohne 12 V) |

TF-Luna-Pinbelegung am Sensor: 1 = 5 V, 2 = RX, 3 = TX, 4 = GND (Pin 5 offen lassen = UART-Modus).

**Display-Modul:** VCC je nach Modul an 5 V (Modul mit eigenem Regler) oder 3,3 V – Datenblatt prüfen, nur einen der beiden Pins verdrahten. Logik ist immer 3,3 V. Resistiver Touch (XPT2046) wird nicht unterstützt.

**Taster-LEDs (ab v1.2 auf der Platine):** U6 → R20 → D10 (Tor auf) → D11 (Tor zu) → D12 (Stopp) → D13 (Licht) → J3 Pin 2 → DIN des Gehäuse-Bands. Lage auf der Platine (x / y in mm): D10 35,1 / 10,4 · D11 35,1 / 65,6 · D12 21,6 / 10,4 · D13 21,6 / 65,6 – jeweils unter dem Lichtschacht der Schalterplatte.

## Pinbelegung ESP32-S3-WROOM-1U (N16R8)

| GPIO | Funktion | GPIO | Funktion |
|---|---|---|---|
| 1 / 2 | TF-Luna 2 RX / TX (J8, Rückwand) | 17 / 18 | TF-Luna 1 TX / RX (J17, Lichtschranke) |
| 43 / 44 | LD2410 TX / RX | 7 | Display RESET |
| 8 / 9 | I²C SDA / SCL | 4 / 5 / 6 | Relais Impuls / Stopp / AUX |
| 10 / 11 / 12 | Display CS / MOSI / SCK | 40 | Display DC |
| 41 | Backlight PWM (High = an) | 42 | Touch INT |
| 13 | Expander INT | 39 | Blinklicht |
| 21 | Summer | 38 / 47 | LED-Kette 1 (Taster + Gehäuse) / LED 2 Tor |
| 3, 14, 15, 16, 48 | frei auf J16 | | |

**PCA9555 (U8, 0x20):** P0.0–P0.3 = Taste 1–4, P0.4/P0.5 = Reed offen/zu, P0.6 = Reserve-Eingang J14, P0.7 = Radar OUT, P1.0 = Status-LED (aktiv low), P1.1 = Touch-Reset, P1.2–P1.7 = frei auf J16.

## WLAN-Antenne (ESP32-S3-WROOM-1U)

Seit dem 30.11.2026 sitzt auf der Platine das **ESP32-S3-WROOM-1U-N16R8** (LCSC C3013946) statt des WROOM-1. Es hat keine Leiterplatten-Antenne, sondern eine **U.FL-Buchse** (IPEX MHF I, kompatibel mit Hirose U.FL und Amphenol AMC) für eine externe Antenne. Pinbelegung und Lötpads sind identisch, die Firmware braucht keine Umstellung.

**Teile (selbst kaufen):**

| Teil | Menge | Hinweis |
|---|---:|---|
| Pigtail **U.FL (IPEX MHF I) → RP-SMA-Einbaubuchse**, ca. 15 cm, Kabel 1,13 mm | 1 | Buchse mit Mutter und Zahnscheibe, Gewinde 1/4"-36 UNS |
| **WLAN-Antenne 2,4 GHz, RP-SMA-Stecker**, 2–3 dBi, mit Knickgelenk | 1 | z. B. die üblichen „Router-Stabantennen“ |

> [!IMPORTANT]
> Pigtail und Antenne müssen **beide RP-SMA** (oder beide SMA) sein. WLAN-Antennen sind fast immer RP-SMA. SMA und RP-SMA lassen sich zwar zusammenschrauben, haben dann aber keinen Kontakt.

**Einbau:**
1. Pigtail senkrecht auf den U.FL-Stecker am Modul drücken (rechts an der Modulkante zum Platinenrand), bis er hörbar einrastet. Zum Lösen senkrecht abhebeln, nie am Kabel ziehen (U.FL hält nur etwa 30 Steckzyklen).
2. Kabel im Spalt zwischen Platinenrand (Modulseite) und linker Gehäusewand nach oben führen.
3. RP-SMA-Buchse von innen durch die 6,5-mm-Bohrung in der **linken Seitenwand oben** stecken (`ANT_Y`/`ANT_Z` in der `.scad`), aussen Zahnscheibe und Mutter festziehen.
4. Antenne aufschrauben und mit dem Knickgelenk senkrecht nach oben drehen. Möglichst nicht direkt an Metall (Torschiene, Blechtor) montieren.
5. Nicht ohne Antenne betreiben: Ohne Antenne gibt es praktisch keinen Empfang.

**Sendeleistung:** In der Firmware steht `wifi_power: "17dB"` (oben bei `substitutions`). Erlaubt sind in der Schweiz und der EU 20 dBm (100 mW) EIRP, also Sendeleistung plus Antennengewinn. Für eine 2–3-dBi-Antenne passen 17 dB, bei 5 dBi 15 dB. Das WLAN-Signal steht auf der Webseite unter **Info** und in Home Assistant („WLAN Signal“).

## Bestellung bei JLCPCB

1. `garage-controller-v1.2-gerber.zip` hochladen (ab v1.2 die einzige Platine – keine Tasterplatine mehr): 2 Lagen, 1,6 mm, bleifrei HASL, Farbe nach Wunsch.
2. „PCB Assembly“ → Top Side → **Standard** (das ESP32-Modul und die WS2812B-2020 sind bei JLC „Standard Only“).
3. `JLCPCB_BOM.csv` und `JLCPCB_CPL.csv` hochladen.
4. Alle 34 Positionen haben eine LCSC-Nummer, am 01.12.2026 bei JLCPCB live geprüft und lieferbar (neu in v1.2: WS2812B-2020-V6 C52917434, am 08.12.2026 geprüft – ersetzt C965555 ohne Lagerbestand; Extended, MSL 5a, JLC heizt sie aus). Ersetzt: 100 k C17407 (nicht mehr lieferbar) → C149504. Neu: F1 C2943634, F2/F3 C139284, D1 C22452, C1/C2 C13585, U2 C191884, L1 C79272, R2 C17455, R7 C17936, D5 C2297, U5 C3025163, U6/U7 C7484.
5. Gleiche Teile in mehreren BOM-Zeilen (100 k, 22 µF, RESET/BOOT) markiert JLC mit einem Hinweis – einfach bestätigen.
6. **Drehungen:** `make_outputs.py` korrigiert sie für JLC (SOT-23, SOT-23-5, SOT-223 +180°; SOT-23-6, TSSOP-24 +270°). In der JLC-Vorschau am 01.12.2026 kontrolliert: Pin 1 überall an der Markierung, Dioden-Kathoden richtig. D10–D13 (WS2812B-2020-V6, Pin 1 = DOUT oben links) am 08.12.2026 geprüft: passt mit 0°, keine Korrektur nötig.
7. Das ESP-Modul ist das **WROOM-1U-N16R8 (C3013946)** mit U.FL-Buchse. Es liegt ganz auf der Platine; die Antenne kommt extern ans Gehäuse (siehe „WLAN-Antenne“).

**Selbst löten (THT):** 3 × Relais Omron G5V-1-DC5, Schraubklemmen 3,5 mm (Phoenix PT 1,5 oder KF350, **7 × 3-polig**, bei J1/J4/J5/J6 bleibt Pin 3 frei), JST-XH stehend (6 × 4-polig, 2 × 5-polig für J9 und J15; J14 2-polig optional), Wannenstecker 2 × 7 (2,54 mm) für das Display-Flachbandkabel, passiver Summer 12 mm, Stiftleiste 2 × 8 (optional).

## Firmware

1. In Home Assistant → ESPHome → neues Gerät → YAML einfügen.
2. In `secrets.yaml` ergänzen: `wifi_ssid`, `wifi_password`, `ap_password`, `api_key` (32 Byte Base64, ESPHome erzeugt einen), `web_username`, `web_password` (Login der Webseite). Vorlage: `firmware/secrets.example.yaml`.
   `garage-web.js` in denselben Ordner wie die YAML legen (in Home Assistant: `/config/esphome/`).
3. Erstes Flashen per USB-C. Falls nötig, BOOT halten und RESET drücken. Danach Updates per WLAN, über ESPHome oder im Browser (Webseite → Einstellungen → Firmware-Update, Datei im „OTA format“).
4. Anzahl LEDs oben bei `led1_count` / `led2_count` eintragen. **Achtung:** `led_chain_count` (= 4 + led1_count) und `led_band_last` (= 3 + led1_count) mit anpassen.
5. Display: Falls Farben vertauscht oder invertiert sind, `color_order` (RGB/BGR) bzw. `invert_colors` ändern. Die Drehung steht bei `lvgl:` (`rotation: 180` = Stiftleiste des Displays oben im Gehäuse), sie dreht Bild und Touch.

**Webseite (`garage-web.js`):** `http://garage-controller.local` (oder die IP), Login aus `secrets.yaml`. Läuft komplett auf dem ESP, ohne Internet.
- **Drei Menüpunkte:** Steuerung, Einstellungen, Info (auf dem Handy als Leiste unten).
- **Steuerung** zeigt dasselbe wie das Display: Torstatus, Temperatur, Feuchte, Auto, Lichtschranke, Laser-Fehler und die Tasten **Tor** (zu → auf, fährt → Stopp, sonst → zu; gleiche Logik über das Skript `door_button`) und **Licht**.
- **Einparken / Hindernis:** Die Seite schaltet wie das Display automatisch auf die grosse Abstandsanzeige (grün → gelb → rot, „STOP“) bzw. den roten Hindernis-Bildschirm. Gedacht fürs Handy in der Halterung.
- **Sonne oben rechts:** Bildschirm anlassen. Ohne HTTPS geht das über ein stummes Mini-Video; während des Einparkens schaltet es sich selbst ein.
- **Einstellungen:** alle Einstellungen (Tor, Licht & Präsenz, Einparkhilfe, alle LEDs mit Helligkeit/Farbe/Effekt), Live-Sensoren, Ereignisse, Neustart.
- **Info-Seite:** Firmware-Version (`fw_version` oben in der YAML), Build-Zeit, ESPHome-Version, lokaler Name, IP, WLAN, Signal, MAC, Laufzeit, Neustart-Grund, Speicher, ESP-Temperatur, Live-Log.
- Vorschau ohne Controller: Seite mit `?demo` öffnen.
- Neue Entitäten dafür (auch in Home Assistant, meist als Diagnose): „Tor Taste“, „Einparken Restabstand“, „Hindernis-Anzeige“, Info-Sensoren. Die Webseite sucht Entitäten **nach Namen** – wer einen Namen in der YAML ändert, muss ihn oben in `garage-web.js` mitändern.
- **Firmware-Update im Browser (ab 1.2.0):** Einstellungen → Firmware-Update. Die Seite sichert vorher die Einstellungen und bietet danach „Wiederherstellen“ an, falls etwas abweicht.
- **Übersicht (ab 1.2.0):** Info zeigt installierte und neueste Version (aus `fw_version` auf GitHub `main`, braucht Internet auf dem Handy) und den Zustand der Bauteile.

**Neu in 1.4.3: Einparkanzeige am Gehäuse-Band**
- **„Einparken am Gehäuse“** (ein/aus, ab Werk ein): Beim Heranfahren füllt sich der Rahmen von oben über beide Seiten nach unten und wechselt von Grün über Orange zu Rot. Am Stopp-Punkt blinkt der ganze Rahmen rot. Unabhängig von „LED Gehäuse“ und von der Parkanzeige am Tor.
- **Start und Stopp** sind dieselben Werte wie bei der Anzeige am Tor („Parkanzeige Start“, „Parkanzeige Stopp“). Braucht den Laser hinten und den Bewegungsmelder.
- **Ende:** 20 s nachdem das Auto steht, danach kommt der Zustand von vorher zurück. Ein geparktes Auto löst nichts aus, erst eine Bewegung ab 8 cm.
- Fährt das Tor, geht die Torfahrt vor.

**Neu in 1.4.2: Warnblinken einstellbar, Farben am Gehäuse-Band richtig**
- **„Warnblinken am Gehäuse“** (ein/aus) und **„Warnblinken Farbe“**. Der Warnton bleibt eine eigene Option. Ist eines von beiden ein, wartet der Controller 4 s, bevor das Tor schliesst. Sind beide aus, schliesst es sofort.
- **„LED Gehäuse Farbfolge“** (Webseite und Home Assistant, ab Werk RGB): Reihenfolge der Farben im Datensignal des Streifens. Bis 1.4.1 fest GRB, dadurch leuchtete Orange grün. Stimmen die Farben nicht, hier umstellen. Die 4 Taster-LEDs hängen an derselben Kette und brauchen GRB, ihr Effekt „Status“ rechnet das zurück. Andere Farben oder Effekte für „Taster Beleuchtung“ erscheinen dagegen vertauscht.
- **Display-Menü:** Licht → LED-Rahmen.

**Neu in 1.4.1: Torfahrt am Gehäuse-Band als eigene Option**
- **„Torfahrt am Gehäuse“** (ein/aus, ab Werk ein): Die Fahrt wird angezeigt, egal ob „LED Gehäuse“ ein oder aus ist. Danach kommt der Zustand von vorher zurück. Das Warnblinken vor dem Schliessen ist davon unabhängig.
- **Farben** für Öffnen (ab Werk Grün) und Schliessen (ab Werk Orange): Orange, Rot, Gelb, Grün, Türkis, Blau, Violett, Weiss. Farbwerte in der YAML unter `torfarben`.
- **Helligkeit** richtet sich nach dem Umgebungslicht, wie beim Display.
- Einstellbar im Display-Menü unter Licht → LED-Rahmen (ab 1.4.2), auf der Webseite unter „LED-Rahmen“ und in Home Assistant.

**Neu in 1.4.0: Torfahrt auf Display und Gehäuse-Band**
- **Display:** Temperatur und Feuchte ganz oben, darunter das Tor als Bild, das beim Öffnen und Schliessen mitfährt. Tasten „Tor“ und „Licht“ kleiner und in gleicher Schrift. Die Webseite hat dieselbe Reihenfolge.
- **Gehäuse-Band:** zeigt die Fahrt (Effekt „Torfahrt“). Beim Schliessen läuft oranges Licht von oben Mitte links und rechts herunter, bis der Rahmen ganz zu ist. Beim Öffnen läuft es grün wieder nach oben. Danach kommen Farbe, Helligkeit und Effekt von vorher zurück.
- **Behoben:** Das Warnblinken schaltete ein eingeschaltetes Gehäuse-Band danach aus.
- **Stellung geschätzt:** Der Antrieb meldet keine Position. Die Anzeige läuft mit der Zeit mit (Startwert 15 s) und gleicht an den Reedkontakten ab. Nach der ersten vollen Fahrt je Richtung kennt der Controller die echte Fahrzeit. Nur Anzeige, die Schutzfunktionen benutzen sie nicht.
- **Lage des Bands:** `led_rahmen_start` (Abstand der ersten LED von der unteren linken Ecke in mm) und `led_rahmen_dir` (1 = im Uhrzeigersinn, -1 = andersherum) oben in der YAML.

**Neu in 1.3.1 und 1.3.2 (Philipp)**
- **Gehäuse-Band:** 80 LEDs (`led1_count`), der Streifen liegt in einem Stück in der Nut.
- **Home Assistant:** alle Sensoren in einem Gerät „Garage Sensoren“, dazu „Garage Simulation“.

**Neu in 1.3.0: Menü auf dem Display**
- **Öffnen:** 3-mal schnell oben auf die Anzeige tippen (nicht auf die Tasten „Tor“ und „Licht“). Geht auch während der Einparkanzeige. Auf dem Hauptbildschirm ist absichtlich nichts davon zu sehen. Weitere schnelle Tipps lösen im Menü nichts aus.
- **Info:** Firmware, Build-Zeit, ESPHome, Name, IP, WLAN, Signal, Laufzeit, Temperatur, Speicher, Neustart-Grund.
- **Sensoren:** Messwerte live (zum Ausrichten der Laser mit Signalstärke), fehlende Teile rot.
- **Tor, Licht, Einparken:** dieselben Einstellungen wie auf der Webseite, gleich gespeichert. Bei den Abständen steht der aktuelle Messwert dabei. + und − halten zählt weiter.
- **Gerät:** Simulation, Neustart (zweimal tippen, gesperrt während das Tor fährt).
- Nach 60 s ohne Berührung schliesst sich das Menü. Ein Hindernis verdrängt es sofort. Die vier Taster steuern das Tor auch im Menü.
- Nur auf der Webseite: Farben und Effekte der LEDs, Sichern/Laden, Update, Log.

**Neu in 1.2.1 (erster Test auf der Hardware, 28.12.2026)**
- **Bild und Touch um 180° gedreht**, passend zum Einbau (Stiftleiste oben).
- **LED-Ausgänge:** je `rmt_symbols: 96`. Vorher belegte der erste Streifen den ganzen Speicher, der zweite startete nicht („rmt_enable: invalid argument“ im Log).
- **Lichtsensor:** misst jede Sekunde statt alle 10 s, gemeldet wird ab 10 % Änderung oder einmal pro Minute.
- **Display-Beleuchtung lässt sich nur mit Zusatzwiderstand schalten und dimmen:** Das Display zieht seinen LED-Eingang selbst auf 3,3 V (R7, 10 kΩ), die Platine kann ihn nur einschalten. **1 kΩ zwischen LED und GND** (J19 Pin 10 und Pin 3/4) behebt das. Bei der nächsten Platinenversion einplanen.

**Neu in 1.2.0**
- **Kompiliert:** Bis 1.1.3 brach der Bau ab (`id: exp` kollidiert mit einer C-Funktion).
- **Ohne Home Assistant / WLAN** läuft der Controller normal weiter (kein Neustart nach 15 Minuten).
- **Display:** Der erste Tipp auf das dunkle Display weckt nur, erst der nächste löst eine Taste aus.
- **Laser-Ausfall:** Fällt der Laser während des Schliessens aus, öffnet das Tor wieder (abschaltbar: „Bei Laser-Ausfall wieder öffnen“). War er schon vorher defekt, sperrt der Controller das Schliessen; Funksender und Wandtaster am Antrieb gehen weiter.
- **Richtung:** Eigene Fahrbefehle werden nicht mehr mit dem Blinklicht verwechselt. Steht das Tor halb offen und soll in dieselbe Richtung weiter, fährt es kurz in die Gegenrichtung (der Antrieb wechselt bei jedem Start die Richtung).
- **Schranke schon belegt**, wenn jemand mit dem Funksender schliesst: Das Tor öffnet wieder.
- **Home Assistant:** Laser vorne, Laser hinten, Autosensor, Bewegungsmelder, Umgebung und Simulation sind eigene Geräte (ab 1.3.2 nur noch „Garage Sensoren“ und „Garage Simulation“).
- **VL53L1X an J11** (optional): „Abstand Motorhaube“, hat bei „Auto in Garage“ Vorrang, solange er etwas misst.
- **Gehäuse-LED:** 76 LEDs (COB 160/m).

**Simulation (ab 1.2.0):** Schalter „Simulation“ (Webseite oder Home Assistant). Alle Relais sind gesperrt, das Tor (15 s Fahrt) und die Sensoren werden nachgespielt: Lichtschranke, Laser-Ausfall, Person, Abstand Auto, Funksender, komplettes Einparken. Startet nur bei stehendem Tor, ist nach einem Neustart immer aus. **Solange sie an ist, bedient der Controller das echte Tor nicht und überwacht es nicht.**

**Tests am PC (`firmware/test/`):** `pc_firmware.py` macht aus der YAML ein PC-Programm mit derselben Logik, `logik_test.py` spielt damit die kritischen Abläufe durch, `mock_geraet.py` ist ein simuliertes Gerät für die Weboberfläche.

**Display (LVGL):** Ruhe-Seite mit Torstatus, Temperatur, Feuchte, Auto, Lichtschranke und zwei Touch-Tasten (Tor, Licht). Beim Einparken schaltet es automatisch auf die Abstandsanzeige (grosse Zahl, Hintergrund grün → gelb → rot, „STOP“). Bei einem Hindernis 10 s roter Bildschirm. Beleuchtung geht bei Radar-Präsenz, Touch oder Tastendruck an, nach 2 min aus; Helligkeit nach BH1750.

**Taster (beleuchtet):** 1 = Tor auf (grün), 2 = Tor zu (blau), 3 = Stopp (rot), 4 = Licht (warmweiss). Hervorgehoben wird jeweils die sinnvolle Taste (Tor zu → „Tor auf“ hell, Tor offen → „Tor zu“ hell, Tor fährt → „Stopp“ pulsiert rot). Doppelklick und langer Druck gehen weiterhin als Ereignis an Home Assistant.

**Einstellungen in Home Assistant:** Lichtschranke-Schwelle, Reaktion bei Hindernis (testen, was dein Antrieb beim Impuls während der Fahrt macht), Auto-Schwelle, Parkanzeige Start/Stopp, Warnton, Licht automatisch.

**Parkanzeige (LED 2):** Geht beim Öffnen des Tors an. Der Balken wächst mit der Annäherung (grün → gelb → rot), am Stopp-Punkt blinkt der ganze Streifen rot. Nach 3 Minuten oder beim Schliessen geht er aus. Ohne TF-Luna 2 leuchtet nur eine blaue LED in der Mitte.

## Verhalten Chamberlain ML1000EV (geklärt)

- Impuls an Klemme 1+2: Fahren → Stopp → beim nächsten Impuls **immer Richtungswechsel**. Firmware-Einstellung: „Doppelimpuls (Stopp, dann Auf)“ (Standard).
- Schlupftür-Kontakt (Klemme 4+5) wird nicht benötigt. J5 bleibt frei, K2 bleibt als Option bestückt.
- Blinklicht-Ausgang (Klemme 6+7): laut Zubehör FLA1-LED 24 V DC. Optional einmal nachmessen.
- Der Shelly an Klemme 1+2 wird durch J4/K1 ersetzt (in der Testphase parallel möglich).

## Gehäuse und Bedienteil (Entwurf, Stand 30.11.2026)

> Das Konzept ist in v1.1 in Platine, Firmware und Gehäuse umgesetzt (siehe „Gehäuse – druckbare Teile“ und „Auswirkungen auf Platine und Firmware“).

### 3D-Modelle (drehbar, mit Display-Ansichten und LED-Effekten)

- **Taster unbeleuchtet:** `3d-modell/bedienteil-unbeleuchtet.html`
- **Taster beleuchtet (RGB):** `3d-modell/bedienteil-beleuchtet.html`

Die HTML-Dateien herunterladen und im Browser öffnen (three.js wird von cdnjs geladen, also Internet nötig).

Beide Modelle zeigen das Gehäuse im Hochformat mit 4"-Display, 4 rechteckigen Tastern, umlaufendem LED-Band und Kabeln oben. Umschaltbar sind die Ansichten Ruhe, Einparkhilfe, Tor fährt und Hindernis.

### Montageort

- **Ein Gerät, vorne auf der Fahrerseite neben dem Tor** auf Augenhöhe (ca. 1,4 m), beim bestehenden Taster. Fahrer sitzt links, Auto wird **rückwärts** eingeparkt, Laufweg nach dem Aussteigen links am Auto vorbei nach vorne zum Tor.
- Beim Einparken ist das Gerät durch die Frontscheibe sichtbar, beim Hinausgehen läuft man daran vorbei.
- **Seitenwände sind Brandschutzwände:** dort nicht bohren, nur kleben (z. B. 3M VHB oder Dual Lock, Primer auf Beton). Decke und Bereich neben dem Tor dürfen gebohrt werden.
- Hintere Tür führt in den Garten (nicht ins Haus), Rückwand ist durch Regal belegt.

### Gehäuse

- Hochformat, ca. **96 × 172 × 42 mm** (v1.1, siehe unten; der erste Entwurf mit 158 mm reicht für das 4"-Modul mit 108 mm Leiterplatte plus zwei Tastenreihen nicht), Druck über Druckservice.
- **Antenne links oben:** RP-SMA-Einbaubuchse für die externe WLAN-Antenne (Knickgelenk nach oben).
- **Kabel oben** über 5 Kabelverschraubungen M12 (von links: TF-Luna 2, 12 V, Motor + Reed, LED Tor, VL53L1X), jeweils mit Tropfschlaufe. **Unten** eine sechste M12 für die Lichtschranke (TF-Luna 1), in einen Sockel eingedreht, weil die Platine innen direkt an der Unterkante sitzt.
- **Unten:** Lüftungsschlitze (Temperatur/Feuchte-Sensor dort platzieren, weg von ESP und Spannungswandler) und USB-C für Service.
- **Front:** umlaufendes LED-Band unter milchiger Abdeckung in einer 10-mm-Nut (ca. 30 LEDs bei 60 LED/m), Display oben, 4 rechteckige Taster darunter (2 × 2), Lichtsensor-Fenster mittig zwischen den Tasten (neben dem Display ist kein Platz).

### Display

- **4" SPI-TFT, ST7796S, 480 × 320**, mit kapazitivem Touch (FT6336U, I²C), hochkant eingebaut (der ST7796 ist nativ hochkant; `lvgl: rotation: 180`, weil die Stiftleiste oben im Gehäuse sitzt). Alternative: 3,5" IPS (besser von schräg ablesbar, die 4"-Module sind meist TN).
- Bezugsquelle z. B. AliExpress, ca. 10–20 $ mit Touch.
- **Ansichten je nach Situation (LVGL-Seiten)** – in v1.1 umgesetzt: Ruhe, Einparkhilfe, Hindernis:
  - Ruhe: Torstatus, Temperatur, Feuchte, Auto in Garage.
  - Einparkhilfe: nur der Abstand, sehr gross, Farbe grün → orange → rot, Segmentbalken; bei Stopp-Punkt ganzer Bildschirm rot „STOPP“.
  - Tor fährt: grosse Prozentzahl mit Fortschrittsbalken.
  - Hindernis: ganzer Bildschirm rot mit Warndreieck.
  - Zurück zur Ruheansicht, wenn der Abstand ca. 20 s still steht.

### Taster

- 4 rechteckige Taster (ca. 26 × 14 mm), Belegung: Tor auf, Tor zu, Stopp, Licht.
- **Beleuchtet (ab v1.2):** MX-kompatible Schalter in der gedruckten Schalterplatte, milchig-transluzente Kappen, geführt über Stege an den Schmalseiten (statt Stabilisator). Die RGB-LEDs (WS2812B-2020) sitzen auf der Hauptplatine; Lichtschächte an der Schalterplatte bringen das Licht unter die Kappen. Die 4 LEDs hängen am Anfang der LED-Datenleitung des Gehäuses.
- Farben: Grün = Tor auf, Blau = Tor zu, Rot = Stopp, Warmweiss = Licht. Je nach Situation wird die passende Taste hervorgehoben (z. B. Stopp pulsiert rot, während das Tor fährt).
- **Variante unbeleuchtet:** 12×12-mm-Taktschalter mit gedruckter Kappe.

### LED-Streifen

- **WS2815, 12 V**, einzeln adressierbar mit Backup-Datenleitung, für Gehäuse-Band und Torposition. Kein grosser 5-V-Wandler nötig. Datenleitung weiterhin über Pegelwandler (74AHCT1G125).
- **LED Torposition/Warnlicht:** fest in der Torlaibung auf der Beifahrerseite, nicht am beweglichen Torblatt.
- Optional später: geklebter Streifen hinten auf der Fahrerseite für den Aussenspiegel.

### Gehäuse – druckbare Teile (v1.2)

Quelle: `gehaeuse/garage-gehaeuse.scad` (OpenSCAD, alle Masse oben als Parameter). Erzeugt mit `gehaeuse/build.sh`. Druckeinstellungen, Bambu-Studio-Projekt und Testteil: [`gehaeuse/DRUCKEN.md`](../gehaeuse/DRUCKEN.md). STL-Dateien:

| Teil | Datei | Material / Druck |
|---|---|---|
| Frontteil (Display-Fenster, Tastenführungen, LED-Nut, Steckrand mit Fase) | `gehaeuse-front.stl` | PETG/ASA dunkel, Front nach unten |
| Unterteil (Wandteil mit Platine, 5 × M12 oben und 1 × M12 unten mit gedrucktem Gewinde in herausnehmbaren Einschüben `gehaeuse-kabelleiste.stl` / `gehaeuse-kabelstein.stl`, Lüftung + USB-C unten, RP-SMA-Bohrung links oben, 2 Schlüssellöcher) | `gehaeuse-tray.stl` | PETG/ASA, Rückseite nach unten |
| LED-Abdeckung für die Nut | `gehaeuse-diffusor.stl` | PETG Translucent, 0,8 mm |
| Schalterplatte für 4 × MX (1,5 mm) mit 4 Lichtschächten | `gehaeuse-platte.stl` | PETG deckend (Gehäusefarbe), Vorderseite nach unten |
| 4 Tastenkappen 26 × 14 mm mit Symbolen | `gehaeuse-kappen.stl` (+ `gehaeuse-symbole.stl` für eingelegte Symbole) | transluzent (PETG natur oder Resin), Oberseite nach unten, 100 % Füllung |
| Testteil für Passungen | `gehaeuse-test.stl`, `gehaeuse-testkappe.stl` | zuerst drucken |

**Aufbau:**
- Unterteil mit 2 Schrauben (Schlüssellöcher) an die Wand neben dem Tor. Platine auf 4 Dome (M3-Gewindeeinsätze, 5 mm Abstand), Bauteile nach vorne.
- Frontteil trägt Display, Taster und LED-Rahmen. Es steckt mit einem 5-mm-Rand im Unterteil und wird seitlich mit 4 × M3 × 8 (Zylinderkopf, Kopf liegt aussen auf) in Gewindeeinsätze verschraubt. Die Verbindung zur Platine läuft über das Display-Flachbandkabel (J19) und das Tasterkabel (J15), also lange genug lassen, damit sich die Front aufklappen lässt.
- LED-Band (12-V-COB WS2812B, 5 mm) in die Nut kleben, Kabel durch den Schlitz unten links nach innen. Nach dem Leuchttest den Diffusor bündig einkleben.
- MX-Schalter von vorne in die Schalterplatte, auf der Rückseite verdrahten (gemeinsame Masse + je ein Draht, XH-5-Pigtail an J15). Platte mit 4 × M3 × 6 in die Gewindeeinsätze der Dome hinter den Tastenführungen. Die Lichtschächte zeigen nach hinten und stehen beim Schliessen des Gehäuses 2 mm über den Taster-LEDs der Platine. Kappen: Die Führungsstege an den Schmalseiten gleiten in der Führung, darum ist kein Stabilisator nötig.
- WLAN-Antenne: RP-SMA-Buchse des Pigtails in die Bohrung links oben, Pigtail auf U1 stecken (siehe „WLAN-Antenne“).
- Lichtfenster (3 mm) mittig zwischen den Tasten. Das BH1750-Modul wird hinten auf die Schalterplatte geklebt, Sensor auf das 5-mm-Loch. SHT40 unten links bei den Lüftungsschlitzen, Radar LD2410C im freien Raum über der Platine mit Blick nach vorne (Kunststoff stört das Radar nicht).

**Vor dem Druck nachmessen** und in der `.scad` anpassen: Display-Modul (`MOD_W`, `MOD_H`, `ACT_*`, `ACT_TOP`), MX-Schalter (`STEM_TOP`, Plattenausschnitt 14,0 mm), Kabelverschraubung (`GLAND_TH` = Durchmesser des gedruckten Gewindes, mit dem Gewindetest prüfen), Antennenbuchse (`ANT_HOLE`, bei Buchsen mit Abflachung zusätzlich `ANT_FLAT`). Dafür zuerst das Testteil drucken (Platte 1 im 3MF).

### Tastenbeleuchtung (v1.2, ersetzt die Tasterplatine)

- Je Taste eine **WS2812B-2020** auf der Hauptplatine (D10–D13) mit 100 nF daneben. Sie liegt unter dem äusseren Flügel der Kappe: die Kappe ist 26 mm breit, der Schalter nur 14 mm.
- **Lichtschacht** an der Rückseite der Schalterplatte, innen 4 × 7 mm, Wand 1 mm, 18,3 mm lang, endet 2 mm über der Platine (darunter dürfen nur flache SMD-Teile liegen; geprüft). Oben öffnet er sich durch ein Fenster in der Platte in die Kammer aus Führungshülse, Platte und Kappe.
- Lage im Gehäuse (Parameter in `garage-gehaeuse.scad`): `LED_U = 27,6` mm ab Mitte, `LED_DV = [-1,5, 3,0]` mm gegenüber der Tastenmitte (obere / untere Reihe). Dieselben Werte stehen in `pcb/scripts/gen_board.py` (`LED_Y`, `LED_DV`). Wer eines ändert, muss das andere mitziehen.
- Kappen transluzent (PETG Translucent/natur, 100 % Füllung), Schalterplatte und Frontteil deckend – sonst leuchten die Tasten ineinander.
- Kette: Tor auf (oben links) → Tor zu (oben rechts) → Stopp (unten links) → Licht (unten rechts) → Gehäuse-Band, passend zur Firmware (LED 0–3).
- **Erst testen:** Helligkeit und Gleichmässigkeit lassen sich erst mit der bestückten Platine prüfen. Ist eine Kappe zu ungleichmässig, hilft eine dickere Kappe (`CAP_TOP_T`) oder heller einstellen.

### Verkabelung vom Bedienteil

- 5 Kabel: oben 12 V (2 × 0,82 mm² CCA, doppelt verlegt), Motor + Reed (Netzwerkkabel), TF-Luna 2 (Netzwerkkabel, 5 V und GND doppelt), LED Tor (3 × 0,75), alle im selben Kabelkanal zur Decke; unten TF-Luna 1 (Netzwerkkabel). Seit 25.12.2026 Netzwerkkabel statt LiYCY für alle Sensoren.
- TF-Luna 2: in der Regalmitte an der Rückwand auf Stossstangenhöhe (ca. 55 cm), misst auf die Heckstossstange und erkennt damit auch, ob das Auto in der Garage steht; Kabel ca. 10 m, mit Reserve 12 m.
- TF-Luna 1 (Lichtschranke): unten in der Torlaibung, kurzer Kabelweg.
- Radar, Temperatur/Feuchte, Licht: im Gehäuse. Kein I²C-Kabel ausserhalb des Gehäuses.
- **Alle externen Komponenten mit Steckern, Kabeltyp und Adernbelegung:** README, Abschnitt [Kabelanschlüsse](../README.md#-kabelanschlüsse).

### Auswirkungen auf Platine und Firmware

- ✅ v1.1: OLED durch SPI-TFT ersetzt (J19), Touch FT6336U am I²C-Bus, Pinbelegung angepasst.
- ✅ v1.2: 4 Taster-LEDs (WS2812B-2020) auf der Hauptplatine vor dem Gehäuse-Band in der Datenkette (vorher SK6812 MINI-E auf einer Tasterplatine).
- ✅ v1.1: LVGL-Seiten Ruhe / Einparkhilfe / Hindernis, Tasterbeleuchtung je nach Zustand.
- Offen: Ansicht „Tor fährt“ mit Prozentanzeige (braucht eine Zeitmessung der Torfahrt, der Antrieb liefert keine Position).
- ✅ v1.1: Platine (110 × 80 mm) hochkant im Unterteil, Display und Taster im Frontteil. Passung am ersten Druck prüfen.
- Blinklicht-Eingang J6 (Klemme 6 + 7) läuft im Cat-Kabel zum Motor mit.

## Stand der Prüfung (v1.2, 06.12.2026)

- **Platine v1.2:** neu generiert und geroutet (Freerouting 1.9, KiCad 7.0.11). DRC: 0 unverbundene Pads, keine Abstands- oder Kurzschlussfehler; übrig 176 Hinweise (Bibliotheks-Footprints, Bestückungsdruck). Netze der Taster-LEDs, J3 und J15 in der fertigen Platine kontrolliert. Unter den Schachtwänden liegen nur flache SMD-Teile (≤ 1,5 mm, Luft 2 mm); ESP-Modul 1,3 mm neben dem Schacht oben links.
- **Gehäuse v1.2:** Schalterplatte mit Schächten erzeugt, Druckprüfung OK (`build.sh`), 3MF neu.
- Drehung von D10–D13 in der JLC-Vorschau geprüft (08.12.2026, 0° passt). **Noch offen:** Helligkeit/Gleichmässigkeit der Kappen am Prototyp.

## Stand der Prüfung (Firmware 1.4.3, 29.12.2026)

- Als PC-Version kompiliert, Tor-Logik und Menü am PC durchgespielt (`firmware/test/logik_test.py`). Für den ESP32 nur Konfiguration geprüft und C++ erzeugt, **nicht vollständig kompiliert**. Menü und Torfahrt-Animationen auf dem Gerät noch nicht getestet.

## Stand der Prüfung (Firmware 1.2.0, 25.12.2026)

- Kompiliert mit ESPHome 2026.12.2 (Flash 20 %, RAM 47 %). 20 Abläufe am PC bestanden: Öffnen/Schliessen, Hindernis, zweite Unterbrechung, Laser-Ausfall, Stopp und weiter, Funksender, Vorwarnung abbrechen, Einparken, Touch, Relaissperre.
- **Nicht geprüft:** echte Hardware, also Pins, Farben des Displays, Blinktakt des Antriebs, Laser und Radar, Update auf dem Gerät.

## Stand der Prüfung (v1.1, 30.11.2026)

- **Platine:** komplett geroutet (Freerouting). KiCad-DRC: 0 unverbundene Pads, 0 Abstands- oder Kurzschlussfehler. Übrig sind nur Hinweise zur Beschriftung (Bestückungsdruck über Kupfer oder Rand) und zu Footprint-Bibliotheken. Die Pinbelegung von ESP, PCA9555, J15, J16 und J19 wurde in der fertigen Platine gegen die Tabellen oben geprüft. Beim Wechsel auf das WROOM-1U wurde nur das Modul getauscht: alle 62 Pads liegen deckungsgleich wie beim WROOM-1, die Leiterbahnen sind unverändert, DRC danach wieder sauber.
- **Firmware:** `esphome config` mit ESPHome 2026.11.1 ist fehlerfrei (zuletzt geprüft mit Version 1.1.3 am 01.12.2026). **Ein Kompilieren war in meiner Umgebung nicht möglich** (kein Zugriff auf die Espressif-Downloads). Bitte beim ersten Kompilieren in Home Assistant auf Fehler achten, besonders bei den LVGL-Lambdas.
- **Gehäuse:** Die STL-Dateien wurden aus der `.scad` erzeugt. Die Masse von Display-Modul und MX-Schalter sind Annahmen, siehe „Vor dem Druck nachmessen“.

## Offene Punkte / bekannte Einschränkungen

- Kein separater Schaltplan: Die Netzliste steht im Generator-Skript (`pcb/scripts/gen_board.py`) und in den Tabellen oben.
- I²C läuft mit 100 kHz (Display-Flachbandkabel). Seit 1.1.3 verlässt kein I²C-Kabel mehr das Gehäuse.
- Bestückungsdruck: einige Beschriftungen überlappen (nur Optik, die Funktion ist nicht betroffen).
- LED-Datenleitung zum Tor: bei mehr als ca. 5 m einen Datenverstärker einsetzen. Der Streifen sitzt fest in der Torlaibung (kein Spiralkabel nötig), Kabel siehe README „Kabelanschlüsse“.
- Gehäuse: Entwurf siehe Abschnitt „Gehäuse und Bedienteil“.
