# Gehäuse drucken

Alle Teile sind für den **Bambu Lab P2S** (0,4-mm-Düse, Texturplatte) vorbereitet, drucken aber auf jedem FDM-Drucker mit mindestens 180 × 180 mm Bett. **Stützmaterial ist nicht nötig.** Die Teile liegen schon in Druckorientierung.

## Alle Druckdateien

Die Versionsnummer steht hinten im Namen. Gehäuse: **PETG Matte Schwarz**, Licht: **PETG Translucent**.

| Teil | Datei | Filament |
|---|---|---|
| Frontteil | [`garage-front-PETG-P2S-v1.3mf`](garage-front-PETG-P2S-v1.3mf) | PETG Matte Schwarz |
| Unterteil, 2 Kabel-Einschübe, USB-Abdeckung | [`garage-unterteil-PETG-P2S-v3.3mf`](garage-unterteil-PETG-P2S-v3.3mf) | PETG Matte Schwarz |
| Schalterplatte | [`garage-schalterplatte-PETG-P2S-v2.3mf`](garage-schalterplatte-PETG-P2S-v2.3mf) | PETG Matte Schwarz |
| 4 Tastenkappen (Knöpfe) mit Symbolen | [`garage-kappen-PETG-P2S-v1.3mf`](garage-kappen-PETG-P2S-v1.3mf) | PETG Translucent + PETG Matte Schwarz |
| LED-Abdeckung | [`garage-diffusor-PETG-P2S-v1.3mf`](garage-diffusor-PETG-P2S-v1.3mf) | PETG Translucent |
| Alles zusammen, 5 Platten | [`garage-gehaeuse-P2S-v3.3mf`](garage-gehaeuse-P2S-v3.3mf) | beide |
| Nur zum Testen: M12-Gewinde | [`garage-gewindetest-PETG-P2S-v2.3mf`](garage-gewindetest-PETG-P2S-v2.3mf) | PETG Matte Schwarz |

**Änderungen v2 (28.12.2026), an der bestückten Platine und den Kaufteilen gemessen:**
- Unterteil: oben 5 statt 4 Verschraubungen (VL53L1X dazu), oben und unten gedrucktes M12 × 1,5-Gewinde statt Gegenmutter (Mutter misst 19,1 mm über die Ecken und hat keinen Platz), USB-C-Ausschnitt 16 × 10 mm mit einsteckbarer Abdeckung.
- Schalterplatte: rechte Lichtschächte aussen 0,8 mm schmaler, Luft zu den Schraubklemmen J3 / J18.

**Änderung Unterteil v3 (28.12.2026):** Die Verschraubungen sitzen in zwei Einschüben (`kabelleiste` oben, `kabelstein` unten). Bei abgenommenem Frontteil nach vorne herausziehen: So kommt das Gehäuse weg, ohne die angelöteten JST-Stecker abzutrennen. Das Frontteil hält die Einschübe fest und ist unverändert. Platte 1 (Einschübe) zuerst drucken und das Gewinde prüfen.

## Schnellstart mit Bambu Studio

1. [`garage-gehaeuse-P2S-v3.3mf`](garage-gehaeuse-P2S-v3.3mf) herunterladen und in Bambu Studio öffnen („Als Projekt öffnen“).
2. Drucker **Bambu Lab P2S 0.4 nozzle**, Prozess **0.20mm Standard @BBL P2S** (geändert: 3 Wände, 20 % Füllung) und die beiden Filamente sind schon eingestellt:
   - **Filament 1 – Gehäusefarbe:** Bambu PETG HF (z. B. Dark Gray oder Black)
   - **Filament 2 – Licht:** Bambu PETG Translucent (Transparent 32101)
3. Im Gerätereiter die Filamente den AMS-Fächern zuordnen, Platte wählen, slicen, drucken.

Die Datei enthält fünf Platten. In dieser Reihenfolge drucken:

| Platte | Teile | Filament | Hinweise |
|---|---|---|---|
| 1 | Testteil + Testkappe | 1 + 2 | Passungen prüfen (siehe unten). Kurzer Druck mit wenig Material. |
| 2 | Schalterplatte | 1 | Schalterplatte trägt die MX-Schalter – 1,5 mm, nicht skalieren. Liegt mit der Vorderseite auf dem Bett, die 4 Lichtschächte (18 mm) zeigen nach oben. **Deckend drucken** (Gehäusefarbe, nicht transluzent), sonst leuchten die Tasten ineinander |
| 3 | Frontteil | 1 | Sichtseite liegt auf der Texturplatte und bekommt deren Struktur. Einzeln auch als [`garage-front-PETG-P2S-v1.3mf`](garage-front-PETG-P2S-v1.3mf) (nur PETG Matte Schwarz) |
| 4 | Unterteil, 2 Kabel-Einschübe, USB-Abdeckung | 1 | Rückseite unten. Grösstes Teil |
| 5 | Diffusor + 4 Tastenkappen | 2 (+ 1 für die Symbole) | 100 % Füllung, damit das Licht gleichmässig durchscheint |

<p align="center">
  <img src="vorschau/platte-1.png" width="19%"> <img src="vorschau/platte-2.png" width="19%"> <img src="vorschau/platte-3.png" width="19%"> <img src="vorschau/platte-4.png" width="19%"> <img src="vorschau/platte-5.png" width="19%">
</p>

Material gesamt: ca. 180 g in der Gehäusefarbe und ca. 20 g transluzent, dazu das Spülmaterial für die Symbole. Zeit und Gewicht pro Platte zeigt Bambu Studio nach dem Slicen.

### Tastenkappen zweifarbig (AMS)

Jede Kappe besteht aus zwei Teilen: **Kappe** (Filament 2, transluzent) und **Symbol** (Filament 1, 0,8 mm eingelegt). Leuchtet die Taster-LED, erscheint das Symbol dunkel auf farbigem Grund.

**So kommt das Licht in die Kappe (ab v1.2):** Die LED sitzt auf der Hauptplatine unter dem äusseren Flügel der Kappe (die Kappe ist 26 mm breit, der MX-Schalter nur 14 mm). Ein Schacht an der Rückseite der Schalterplatte führt das Licht durch ein Fenster in der Platte in die Kammer, die Führungshülse, Platte und Kappe bilden. Die milchige Kappe verteilt es. Gedrucktes PETG wird nie glasklar – das ist hier gewollt. Hülsen (Frontteil) und Schalterplatte müssen **deckend** sein. Gedruckt wird mit der Oberseite nach unten, also sind die Farbwechsel nur in den ersten vier Schichten. Bambu Studio stellt dafür einen kleinen Spülturm auf.

**Ohne AMS:** In der Objektliste bei jeder Kappe das Teil „Symbol“ löschen. Das Symbol bleibt dann als 0,8 mm tiefe Vertiefung. Wer will, füllt sie mit Farbe.

## Testdruck (vor dem Gehäuse)

[`garage-testdruck-P2S-v2.3mf`](garage-testdruck-P2S-v2.3mf) ist ein kleines Bambu-Studio-Projekt für den P2S. Damit prüfst du Passungen und Tasten, bevor die Platine da ist und das Gehäuse gedruckt wird.

| Platte | Teile | Filament |
|---|---|---|
| 1 | Testteil – zuerst drucken, Prüfpunkte wie unten unter „Testteil zuerst“. Sparversion: Fenster in der Grundplatte und Führungshülse 1,2 mm, ca. 25 % weniger Material (`TEST_SPAR` in der .scad) | PLA Basic Schwarz |
| 2 | 4 Tastenkappen mit Symbolen, 100 % Füllung. Eine davon (z. B. „Tor auf“) im Testteil prüfen: gleitet sie in der Führung, sitzt sie auf dem MX-Stössel? | PETG Translucent (Kappen) + PETG Matte Schwarz (Symbole) |
| 3 | Schalterplatte – erst drucken, wenn der MX-Schalter im Testteil passt (gleicher Ausschnitt) | PLA Basic Schwarz |

- Filamente: 1 = **Bambu PLA Basic Schwarz (10101)**, 2 = **Bambu PETG Translucent (32101)**, 3 = **Bambu PETG Matte Schwarz (35101)**. Prozess 0.20mm Standard, 3 Wände, 20 % Füllung, Texturplatte, keine Stützen.
- Die Kappen sind schon im endgültigen Material: So siehst du, wie hell sie leuchten, und ob sie in der Führung gleiten. PLA und PETG sind auf getrennten Platten, weil sie schlecht aneinander haften und andere Betttemperaturen brauchen.
- Testteil und Schalterplatte in PLA sind nur zum Prüfen. Für das Gehäuse selbst ist PLA nicht geeignet (siehe „Material und Einstellungen“).
- Die Schalterplatte entspricht dem heutigen Gehäuse (42 mm tief). Bei einer flacheren Gehäusevariante werden die Lichtschächte kürzer.
- Erzeugt von `tools/make_3mf_testdruck.py` (Teil von `./build.sh`).
- **Nur die Tasten:** [`garage-kappen-PETG-P2S-v1.3mf`](garage-kappen-PETG-P2S-v1.3mf) – eine Platte mit den 4 Tastenkappen, Filament 1 = PETG Translucent, 2 = PETG Matte Schwarz (Symbole). Erzeugt von `tools/make_3mf_kappen.py`.

## Passrahmen fürs Display (vor dem Frontteil)

[`garage-passrahmen-PLA-P2S-v1.3mf`](garage-passrahmen-PLA-P2S-v1.3mf), Quelle `passrahmen.scad`: nur zum Prüfen, kommt nicht ins Gerät. Dünner Rahmen (1,2 mm, im Frontteil 3 mm) mit dem Display-Fenster und 4 Domen, Lage wie im Frontteil. PLA Basic Schwarz, Vorderseite nach unten, ca. 2,7 cm³.

1. 4 Ruthex-Einsätze M3 × 5,7 in die Dome einschmelzen. Die Bohrungen gehen durch: Rahmen dabei mit der Vorderseite auf eine flache, hitzefeste Unterlage legen, dann stoppt der Einsatz bündig.
2. Display mit dem Glas nach vorne einlegen, Stiftleiste an der Seite mit „OBEN / Stiftleiste“.
3. Mit 4 × M3 × 6 von hinten durch die Löcher der Display-Leiterplatte festschrauben, nur leicht anziehen.
4. Prüfen: Liegt das Glas satt an der Platte? Sitzt das Bild ringsum gleichmässig im Fenster (ca. 0,5 mm schwarzer Rand)? Display einschalten und ein Testbild ansehen.

Masse: `claude/display-masse.md` im Projekt, Parameter oben in `passrahmen.scad`. Passt alles, kommen die Werte ins Frontteil.

## Testteil zuerst

Das Testteil zeigt mit wenig Material, ob die Masse zu deinen Kaufteilen passen:

| Prüfen | Passt, wenn … | sonst in `garage-gehaeuse.scad` ändern |
|---|---|---|
| MX-Schalter im Ausschnitt links | rastet hörbar ein, sitzt ohne Spiel | `MX_HOLE` (14,0) ±0,1 |
| Testkappe in der Führung (Mitte) | gleitet leicht, klappert kaum | `CAP_CLR` (0,4) |
| Gewindeeinsatz M3 im hohen Dom | lässt sich mit dem Lötkolben gerade einsetzen | `INSERT_D` (4,0) |
| Einsatz im Dom der Schalterplatte | Ruthex M3 × 5,7 sitzt bündig, Dom platzt nicht | Bohrung 4,0 × 6,7 mm, Dom Ø 7,5 (`INSERT_HOLE`, `INSERT_BOSS`) |
| M12-Verschraubung im Gewindetest (eigene Datei) | lässt sich von Hand eindrehen, wackelt nicht (getestet: 12,6 mm = 3 Stege passt, 12,2 und 12,4 zu eng) | `GLAND_TH` (12,7) |
| RP-SMA-Buchse daneben | geht durch, verdreht sich nicht | `ANT_HOLE` (6,5), ggf. `ANT_FLAT` |

Das **Display-Modul** ist am 20.12.2026 nachgemessen (`MOD_*`, `ACT_*`, `GLASS_*`) und mit dem Passrahmen geprüft.

Nach einer Änderung alle Dateien neu erzeugen:

```bash
cd gehaeuse
./build.sh        # STL, Prüfung, Plattenbilder und 3MF
```

Benötigt OpenSCAD und Python 3 mit `numpy`, `trimesh` und `matplotlib`. `build.sh` prüft jedes Teil auf schwebende Körper und grosse Überhänge (`tools/check_print.py`) und baut das Bambu-Projekt (`tools/make_3mf.py`).

## Material und Einstellungen

- **PETG** ist die richtige Wahl für eine Garage: hält Sommerhitze aus (PLA wird ab ca. 55 °C weich) und Gewindeeinsätze sitzen fest. **ASA** geht auch, der geschlossene P2S druckt es gut – dann in Bambu Studio die Filamentprofile tauschen.
- **Texturplatte (PEI)**, ohne Kleber. Auf einer glatten PEI-Platte haftet PETG zu stark – dort Klebestift als Trennmittel.
- Offene PETG-Spulen vorher trocknen (das AMS 2 Pro kann das).
- Andere Drucker: die STL-Dateien unten nehmen, 0,2 mm Schichthöhe, 3 Wände, 20 % Füllung, Diffusor und Kappen 100 %.


## LED-Abdeckung (Diffusor)

[`garage-diffusor-PETG-P2S-v1.3mf`](garage-diffusor-PETG-P2S-v1.3mf): Filament Bambu PETG Translucent (32101), 0,2 mm Schichthöhe, 100 % Füllung, keine Stützen.

0,8 mm dick (4 Schichten), weil der COB-Streifen schon gleichmässig leuchtet. Der Rahmen ist dünn und biegsam: Platte ganz abkühlen lassen und ihn rundum vorsichtig lösen.

Andere Dicke: `DIFF_T` in `garage-gehaeuse.scad` ändern und `./build.sh` starten. Zum Vergleichen gibt es das Teststück `gehaeuse-difftest.stl` mit 0,8 / 1,2 / 2,0 mm.

Die Abdeckung hat keine Clips. Bündig mit der Front einkleben, erst nach dem Leuchttest des Streifens.

## STL-Dateien

| Datei | Teil | Anzahl |
|---|---|---|
| [`gehaeuse-front.stl`](gehaeuse-front.stl) | Frontteil | 1 |
| [`gehaeuse-tray.stl`](gehaeuse-tray.stl) | Unterteil | 1 |
| [`gehaeuse-kabelleiste.stl`](gehaeuse-kabelleiste.stl) | Einschub oben, 5 Gewinde | 1 |
| [`gehaeuse-kabelstein.stl`](gehaeuse-kabelstein.stl) | Einschub unten, 1 Gewinde | 1 |
| [`gehaeuse-usbdeckel.stl`](gehaeuse-usbdeckel.stl) | Abdeckung für den USB-Ausschnitt | 1 |
| [`gehaeuse-gewindetest.stl`](gehaeuse-gewindetest.stl) | Teststück M12-Gewinde (1 / 2 / 3 Stege = 12,2 / 12,4 / 12,6 mm) | – |
| [`gehaeuse-platte.stl`](gehaeuse-platte.stl) | Schalterplatte mit 4 Lichtschächten (Vorderseite unten) | 1 |
| [`gehaeuse-diffusor.stl`](gehaeuse-diffusor.stl) | LED-Abdeckung, 0,8 mm | 1 |
| [`gehaeuse-difftest.stl`](gehaeuse-difftest.stl) | Teststück zur LED-Abdeckung (0,8 / 1,2 / 2,0 mm) | 1 |
| [`gehaeuse-kappen.stl`](gehaeuse-kappen.stl) | 4 Tastenkappen | 1 Satz |
| [`gehaeuse-symbole.stl`](gehaeuse-symbole.stl) | Symbol-Einlagen zu den Kappen (nur Mehrfarbdruck, gleiche Position wie die Kappen) | 1 Satz |
| [`gehaeuse-test.stl`](gehaeuse-test.stl), [`gehaeuse-testkappe.stl`](gehaeuse-testkappe.stl), [`gehaeuse-testsymbol.stl`](gehaeuse-testsymbol.stl) | Testteil | 1 |

Mehrfarbig in einem anderen Slicer: `kappen` und `symbole` zusammen laden und als **ein Objekt mit zwei Teilen** behandeln (nicht einzeln auf dem Bett verteilen).

## Nach dem Druck

Kaufteile: 16 × Ruthex-Einsatz M3 × 5,7, 8 × M3 × 8 Zylinderkopf (4 × Platine, 4 × Seite Front/Unterteil), 8 × M3 × 6 Zylinderkopf (4 × Schalterplatte, 4 × Display), 6 × Kabelverschraubung M12 × 1,5, 2 Wandschrauben Ø 4 mm (Kopf ≤ 8 mm) mit Dübel.

1. **Gewindeeinsätze** mit dem Lötkolben (ca. 220 °C) einsetzen: 4 in die Platinen-Dome des Unterteils, 4 von aussen in den Steckrand des Frontteils (seitlich), 4 in die Dome der Schalterplatte und 4 in die Display-Dome (beide Frontteil innen) – zusammen 16.
2. **Alle 6 Kabelverschraubungen** (5 oben, 1 unten) mit Gummiring, aber ohne Gegenmutter von aussen in die gedruckten Gewinde der beiden Einschübe drehen, dann die Einschübe von vorne ins Unterteil schieben. Geht es am Anfang streng, ein paarmal vor und zurück drehen.
3. LED-Band (12-V-COB, 5 mm) in die Nut kleben, Anfang mit den Adern unten links (von vorne gesehen): dort ist eine Tasche für den Schrumpfschlauch und ein Schlitz durch den Nutboden nach innen. Die Adern an J3 (1 = +12 V, 2 = Daten, 3 = GND). Nach dem Leuchttest den **Diffusor** bündig einkleben.
4. **MX-Schalter** von vorne in die Schalterplatte drücken, bis sie einrasten (die Lichtschächte zeigen nach hinten). Auf der Rückseite verdrahten: ein Draht als gemeinsame Masse von Schalter zu Schalter, dazu je ein Draht pro Schalter, alles an einen **XH-5-Pigtail** für J15 (1 = GND, 2 = Tor auf, 3 = Tor zu, 4 = Stopp, 5 = Licht). BH1750-Modul mit dem Sensor auf das 5-mm-Loch in der Mitte kleben. Platte mit 4 × M3 × 6 in die Einsätze der Dome hinter den Tastenführungen schrauben, dann die **Kappen** aufstecken.
5. **Display** mit dem Glas nach vorne einlegen (Stiftleiste oben) und von hinten mit 4 × M3 × 6 in die Einsätze der Display-Dome schrauben, nur leicht anziehen.

Der ganze Aufbau mit Platine, Antenne und Kabeln steht in der [Anleitung](../docs/ANLEITUNG.md#gehäuse--druckbare-teile-v11).
