# 🚗 Garage-Controller

**Smarte Steuerung für den Chamberlain ML1000EV** – ESP32-S3 mit ESPHome, eingebunden in Home Assistant.
Laser-Lichtschranke, Einparkhilfe, Radar-Präsenz, Klimasensor, 4"-Touch-Display, beleuchtete Taster und adressierbare LED-Streifen in einem selbst gedruckten Gehäuse neben dem Tor.

<p align="center">
  <img src="gehaeuse/gehaeuse-iso.png" alt="Gehäuse mit Display und vier beleuchteten Tastern" width="380">
  &nbsp;&nbsp;
  <img src="pcb/top.png" alt="Hauptplatine, Oberseite" width="420">
</p>

> [!WARNING]
> **Prototyp – nicht physisch getestet.** Platine und Firmware sind geprüft (DRC sauber, `esphome config` fehlerfrei), aber noch nicht gebaut. Erst 5 Stück als Prototyp bestellen.
> Die Laser-Lichtschranke ist eine **Komfortfunktion, keine zertifizierte Sicherheitseinrichtung** – die Kraftabschaltung des Antriebs bleibt die eigentliche Sicherung.

---

## ✨ Funktionen

| | |
|---|---|
| 🚪 **Torsteuerung** | Impuls-Relais an Klemme 1+2, Reedkontakte offen/zu, Fahrtrichtung über den Blinklicht-Ausgang – als `cover` in Home Assistant |
| 🔴 **Laser-Lichtschranke** | TF-Luna (UART) quer im Tor, Auswertung alle 5 ms direkt auf dem ESP. Hindernis beim Schliessen → Tor fährt wieder auf |
| 🅿️ **Einparkhilfe** | Zweiter TF-Luna an der Rückwand: grosse Abstandsanzeige auf dem Display und Farbbalken am LED-Streifen (grün → gelb → rot → STOPP) |
| 📟 **4"-Touch-Display** | ST7796S + FT6336U mit LVGL: Ruhe-, Einpark- und Hindernis-Ansicht, Helligkeit nach Umgebungslicht |
| 🎛️ **4 beleuchtete Taster** | Tor auf · Tor zu · Stopp · Licht – RGB (SK6812 MINI-E), die jeweils sinnvolle Taste leuchtet hervor |
| 🌈 **2 LED-Streifen** | WS2815 (12 V) um das Gehäuse und am Tor, mit Warnblinken vor dem Schliessen |
| 👤 **Präsenz & Klima** | LD2410C-Radar (Licht automatisch), SHT40, BH1750, VL53L1X, Wassermelder |
| 📡 **Extras** | Bluetooth-Proxy für Home Assistant, potentialfreies AUX-Relais, Summer |

## 🧊 3D-Modell

Interaktives Modell des Bedienteils (drehbar, mit Display-Ansichten und LED-Effekten):

- [`3d-modell/bedienteil-beleuchtet.html`](3d-modell/bedienteil-beleuchtet.html) – Taster mit RGB-Beleuchtung (bevorzugt)
- [`3d-modell/bedienteil-unbeleuchtet.html`](3d-modell/bedienteil-unbeleuchtet.html) – einfache Taster

Datei herunterladen und im Browser öffnen. Das Modell zeigt das Design-Konzept; massgeblich für den Druck sind die Masse in `gehaeuse/garage-gehaeuse.scad` (96 × 172 × 42 mm).

## 📁 Aufbau des Repos

```
├── firmware/      ESPHome-Konfiguration (garage-controller.yaml)
├── pcb/           Hauptplatine 110 × 80 mm: KiCad, Gerber-ZIP, JLCPCB-BOM/CPL, Stückliste, Vorschau
│   └── scripts/   Generator, Autorouting (Freerouting) und Fertigungsdaten
├── tasten/        Tasterplatine 62 × 36 mm: 4 × MX + 4 × SK6812 MINI-E
├── gehaeuse/      OpenSCAD-Quelle + 6 druckfertige STL-Dateien + Vorschaubilder
├── 3d-modell/     Interaktives 3D-Modell (HTML / three.js)
├── docs/          Ausführliche Anleitung und Planungsnotizen
└── archiv/v1.0/   Vorgängerversion (OLED statt Touch-Display)
```

## 🚀 Schnellstart

**1. Platinen bestellen (JLCPCB)**
- Hauptplatine: `pcb/garage-controller-v1.1-gerber.zip` – 2 Lagen, 1,6 mm, Bestückung **Top / Standard** mit `pcb/JLCPCB_BOM.csv` + `pcb/JLCPCB_CPL.csv`
- Tasterplatine: `tasten/garage-tasten-v1.1-gerber.zip` – Bestückung **Bottom** mit `tasten/JLCPCB_BOM.csv` + `tasten/JLCPCB_CPL.csv`
- ⚠️ LCSC-Nummern und Bauteil-Drehung in der JLC-Vorschau prüfen. THT-Teile (Relais, Klemmen, JST, MX-Schalter) selbst löten – siehe `Stueckliste_komplett.csv`.

**2. Gehäuse drucken**
- STL-Dateien aus `gehaeuse/` (PETG/ASA; Diffusor und Tastenkappen transluzent).
- Vorher Display-Modul, MX-Schalter und Kabelverschraubungen nachmessen und in der `.scad` anpassen – am besten zuerst Schalterplatte + eine Kappe testen.

**3. Firmware flashen**
- In Home Assistant → ESPHome → neues Gerät → Inhalt von `firmware/garage-controller.yaml` einfügen.
- In `secrets.yaml`: `wifi_ssid`, `wifi_password`, `ap_password`, `api_key`.
- Erstes Flashen per USB-C, danach OTA.

**4. Anschliessen**
- J1 = 12 V, J4 → Chamberlain Klemme 1 + 2, J6 ← Klemme 6 + 7 (Blinklicht).
- Alle Anschlüsse, Pinbelegung und Einstellungen: **[docs/ANLEITUNG.md](docs/ANLEITUNG.md)**

## 🔧 Hardware im Überblick

| Bereich | Bauteile |
|---|---|
| Controller | ESP32-S3-WROOM-1-N16R8, PCA9555 I/O-Expander (0x20) |
| Versorgung | 12 V → TPS54202 (5 V / 2 A) → AMS1117 (3,3 V), PTC-Sicherungen, Verpolschutz |
| Ausgänge | 3 × Relais G5V-1 (Impuls, Stopp, AUX – max. 30 V DC / 1 A), 2 × LED-Daten über 74AHCT1G125 |
| Eingänge | Optokoppler PC817 (Blinklicht 10–30 V), Reed, Wasser, 4 Taster |
| Sensoren | 2 × TF-Luna, LD2410C, VL53L1X, SHT40, BH1750 |
| Display | 4" SPI-TFT ST7796S 480 × 320 + kapazitiver Touch FT6336U (Wannenstecker 2 × 7) |

## 🛠️ Selbst neu bauen

Die Platinen werden vollständig per Skript erzeugt (KiCad 7 Python-API + Freerouting):

```bash
sudo apt install kicad kicad-footprints openscad xvfb librsvg2-bin default-jre
# Freerouting 1.9: https://github.com/freerouting/freerouting/releases
export FREEROUTING=/pfad/zu/freerouting.jar

bash pcb/scripts/build.sh                     # Hauptplatine generieren + routen + DRC
(cd pcb/scripts && python3 make_outputs.py)   # Gerber, BOM/CPL, Vorschau
bash tasten/build.sh                          # Tasterplatine
(cd tasten && python3 ../pcb/scripts/make_outputs.py tasten_routed.kicad_pcb garage-tasten-v1.1-gerber.zip)

openscad -o gehaeuse/gehaeuse-front.stl -D 'PART="front"' gehaeuse/garage-gehaeuse.scad   # analog: tray, diffusor, platte, kappen, klemme
```

Das Autorouting ist nicht deterministisch – bleibt eine Verbindung offen („Unverbunden: 1“), einfach erneut ausführen.

## 📋 Status

- ✅ Hauptplatine: geroutet, KiCad-DRC 0 unverbundene Pads, 0 Abstandsfehler (nur Hinweise zu Beschriftung/Footprint-Bibliotheken)
- ✅ Tasterplatine: geroutet, DRC sauber
- ✅ Firmware: `esphome config` (2026.11.1) fehlerfrei – **noch nicht kompiliert**, beim ersten Build auf LVGL-Fehler achten
- ✅ Gehäuse: STL aus der `.scad` erzeugt, Masse von Display und MX-Schalter sind Annahmen
- ⏳ Offen: Ansicht „Tor fährt“ mit Prozentanzeige, Prototyp bauen und testen

Details und bekannte Einschränkungen: [docs/ANLEITUNG.md](docs/ANLEITUNG.md#offene-punkte--bekannte-einschränkungen)
