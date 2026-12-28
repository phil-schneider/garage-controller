# 🚗 Garage-Controller

**Smarte Steuerung für den Chamberlain ML1000EV** – ESP32-S3 mit ESPHome, eingebunden in Home Assistant.
Laser-Lichtschranke, Einparkhilfe, Radar-Präsenz, Klimasensor, 4"-Touch-Display, beleuchtete Taster und adressierbare LED-Streifen in einem selbst gedruckten Gehäuse neben dem Tor.

<p align="center">
  <img src="gehaeuse/gehaeuse-iso.png" alt="Gehäuse mit Display und vier beleuchteten Tastern" width="380">
  &nbsp;&nbsp;
  <img src="pcb/top.png" alt="Hauptplatine, Oberseite" width="420">
</p>

> [!WARNING]
> **Prototyp – nicht physisch getestet.** Platine und Firmware sind geprüft (DRC sauber, Firmware 1.2.0 kompiliert, Tor-Logik am PC simuliert), aber noch nicht auf der Hardware gelaufen. Erst 5 Stück als Prototyp bestellen.
> Die Laser-Lichtschranke ist eine **Komfortfunktion, keine zertifizierte Sicherheitseinrichtung** – die Kraftabschaltung des Antriebs bleibt die eigentliche Sicherung.

---

## ✨ Funktionen

| | |
|---|---|
| 🚪 **Torsteuerung** | Impuls-Relais an Klemme 1+2, Reedkontakte offen/zu, Fahrtrichtung über den Blinklicht-Ausgang – als `cover` in Home Assistant |
| 🔴 **Laser-Lichtschranke** | TF-Luna (UART) quer im Tor, Auswertung alle 5 ms direkt auf dem ESP. Hindernis beim Schliessen → Tor fährt wieder auf |
| 🅿️ **Einparkhilfe** | Zweiter TF-Luna an der Rückwand: grosse Abstandsanzeige auf dem Display und Farbbalken am LED-Streifen (grün → gelb → rot → STOPP), erkennt auch, ob das Auto in der Garage steht |
| 📟 **4"-Touch-Display** | ST7796S + FT6336U mit LVGL: Ruhe-, Einpark- und Hindernis-Ansicht, Helligkeit nach Umgebungslicht |
| 🎛️ **4 beleuchtete Taster** | Tor auf · Tor zu · Stopp · Licht – RGB-LEDs direkt auf der Hauptplatine, gedruckte Lichtschächte bis unter die transluzenten Kappen; die jeweils sinnvolle Taste leuchtet hervor |
| 🌈 **2 LED-Streifen** | WS2815 (12 V) um das Gehäuse und am Tor, mit Warnblinken vor dem Schliessen |
| 👤 **Präsenz & Klima** | LD2410C-Radar (Licht automatisch), SHT40, BH1750 |
| 🌐 **Eigene Webseite** | [Demo](https://phil-schneider.github.io/garage-controller/webseite/) · `http://garage-controller.local`: Menü Steuerung (wie das Display: Tor, Licht, Einpark- und Hindernisansicht fürs Handy im Auto), Einstellungen und Info mit Version, Build-Zeit, IP und Live-Log |
| 📶 **Externe WLAN-Antenne** | ESP32-S3-WROOM-1U mit U.FL, Pigtail auf RP-SMA-Buchse in der Gehäusewand – guter Empfang auch neben Blechtor und Torschiene |
| 📡 **Extras** | Bluetooth-Proxy für Home Assistant, potentialfreies AUX-Relais, Summer |

## 🧊 3D-Modell

### [▶ Live-Simulation ausprobieren](https://phil-schneider.github.io/garage-controller/)

Mit Display-Ansichten (Ruhe, Einparkhilfe, Tor fährt, Hindernis) und LED-Effekten, umschaltbar zwischen beleuchteten und unbeleuchteten Tastern.

**Gehäuse direkt hier drehen** (Maus oder Finger, scrollen zum Zoomen):

```stl
solid bedienteil
facet normal 0 0 0
outer loop
vertex -32.1 43.8 31.4
vertex -33.7 46.1 31.4
vertex -32.2 47.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 44.8 31.4
vertex -32.1 43.8 31.4
vertex -34.4 42.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 43.8 31.4
vertex -33.9 44.8 31.4
vertex -33.7 46.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 42.5 31.4
vertex -35.3 45.1 31.4
vertex -33.9 44.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.7 45 31.4
vertex -35.3 45.1 31.4
vertex -34.4 42.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.2 15.6 31.4
vertex -33.7 18.1 31.4
vertex -32.1 19.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 16.8 31.4
vertex -32.2 15.6 31.4
vertex -34.4 14.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.2 15.6 31.4
vertex -33.9 16.8 31.4
vertex -33.7 18.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 14.5 31.4
vertex -35.3 17.1 31.4
vertex -33.9 16.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.7 17 31.4
vertex -35.3 17.1 31.4
vertex -34.4 14.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.1 15.4 31.4
vertex -32.1 19.4 31.4
vertex -30.2 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 31.6 31.4
vertex -30.2 29.8 31.4
vertex -32.1 19.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.2 13.7 31.4
vertex -32.2 15.6 31.4
vertex -32.1 19.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 19.4 31.4
vertex -33.7 18.1 31.4
vertex -35.1 20.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 18.4 31.4
vertex -35.1 20.7 31.4
vertex -33.7 18.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.7 17 31.4
vertex -35.1 18.4 31.4
vertex -35.3 17.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 18.4 31.4
vertex -37.7 17 31.4
vertex -35.1 20.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.2 47.7 31.4
vertex -33.7 46.1 31.4
vertex -35.1 48.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 46.4 31.4
vertex -35.1 48.7 31.4
vertex -33.7 46.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.7 45 31.4
vertex -35.1 46.4 31.4
vertex -35.3 45.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 46.4 31.4
vertex -37.7 45 31.4
vertex -35.1 48.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 33.3 31.4
vertex -2.5 31.6 31.4
vertex -3.9 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 29.8 31.4
vertex -3.8 33.3 31.4
vertex -3.9 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 29.8 31.4
vertex -30.1 33.4 31.4
vertex -3.8 33.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 29.8 31.4
vertex -31.5 31.6 31.4
vertex -30.1 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 14.1 31.4
vertex -3.6 16 31.4
vertex -2.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 29.8 31.4
vertex -2.5 31.6 31.4
vertex -3.6 16 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 15.5 31.4
vertex -2.3 14.1 31.4
vertex -3.5 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 14.1 31.4
vertex -3.9 15.5 31.4
vertex -3.6 16 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 13.6 31.4
vertex -4.4 15.2 31.4
vertex -3.9 15.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 13.6 31.4
vertex -30.1 15.4 31.4
vertex -4.4 15.2 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 19.4 31.4
vertex -30.1 15.4 31.4
vertex -31.2 13.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.2 13.7 31.4
vertex -30.1 15.4 31.4
vertex -3.5 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.5 31.6 31.4
vertex -3.8 33.3 31.4
vertex -2.3 49.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 47.8 31.4
vertex -2.3 49.3 31.4
vertex -3.8 33.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 47.8 31.4
vertex -2.3 49.3 31.4
vertex -3.9 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 47.8 31.4
vertex -31.2 49.5 31.4
vertex -2.3 49.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.1 33.4 31.4
vertex -32.1 43.8 31.4
vertex -30.2 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.2 47.7 31.4
vertex -30.2 47.8 31.4
vertex -32.1 43.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.1 33.4 31.4
vertex -31.5 31.6 31.4
vertex -32.1 43.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 47.8 31.4
vertex -32.2 47.7 31.4
vertex -31.2 49.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.6 31.6 39
vertex -2.5 31.6 31.4
vertex -1.7 32.2 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 32.2 39
vertex -2.3 49.3 31.4
vertex -2.3 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 49.3 31.4
vertex -1.7 32.2 39
vertex -2.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 49.3 31.4
vertex -3 49.5 33
vertex -2.3 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3 49.5 33
vertex -2.3 49.3 31.4
vertex -3.5 49.6 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 49.3 31.4
vertex -30.8 49.6 33
vertex -3.5 49.6 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.8 49.6 33
vertex -2.3 49.3 31.4
vertex -31.2 49.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.8 49.6 33
vertex -31.8 49.3 39
vertex -30.9 49.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.8 49.6 33
vertex -31.2 49.5 31.4
vertex -31.8 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.2 49.5 31.4
vertex -31.8 49 36
vertex -31.8 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.2 47.7 31.4
vertex -31.8 49 36
vertex -31.2 49.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.8 49 36
vertex -32.2 47.7 31.4
vertex -32.1 48 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 47.9 39
vertex -32.1 48 36
vertex -32.2 47.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 31.6 31.4
vertex -32.1 43.8 39
vertex -32.1 43.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 43.8 39
vertex -31.5 31.6 31.4
vertex -31.6 31.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.6 31.3 39
vertex -31.5 31.6 31.4
vertex -31 31.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 47.8 31.4
vertex -30.2 33.4 42
vertex -30.1 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 33.4 42
vertex -30.2 47.8 31.4
vertex -30.1 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 47.8 31.4
vertex -3.8 47.8 42
vertex -30.1 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 47.8 42
vertex -30.2 47.8 31.4
vertex -3.9 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 33.3 31.4
vertex -3.8 47.8 42
vertex -3.9 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 47.8 42
vertex -3.8 33.3 31.4
vertex -3.8 33.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 33.4 42
vertex -3.8 33.3 31.4
vertex -30.1 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 33.3 31.4
vertex -30.2 33.4 42
vertex -3.8 33.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 16.2 31.4
vertex 2.2 14.1 31.4
vertex 3.8 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.5 31.6 31.4
vertex 3.8 29.8 31.4
vertex 2.2 14.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 33.4 31.4
vertex 31.5 31.6 31.4
vertex 30.1 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 29.8 31.4
vertex 30.2 33.4 31.4
vertex 30.1 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 29.8 31.4
vertex 3.9 33.4 31.4
vertex 30.2 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 29.8 31.4
vertex 2.5 31.6 31.4
vertex 3.9 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 15.4 31.4
vertex 32.6 14.9 31.4
vertex 31.7 13.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.6 14.9 31.4
vertex 30.2 15.4 31.4
vertex 32.4 19.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.1 29.8 31.4
vertex 32.4 19.9 31.4
vertex 30.2 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 19.9 31.4
vertex 30.1 29.8 31.4
vertex 31.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.7 13.9 31.4
vertex 4 15.4 31.4
vertex 30.2 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 15.4 31.4
vertex 2.2 14.1 31.4
vertex 3.6 16.2 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 14.1 31.4
vertex 4 15.4 31.4
vertex 3.5 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 13.6 31.4
vertex 4 15.4 31.4
vertex 31.7 13.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.2 49.5 31.4
vertex 32.3 43.4 31.4
vertex 31.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 43.4 31.4
vertex 31.2 49.5 31.4
vertex 32.1 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.5 31.6 31.4
vertex 30.2 33.4 31.4
vertex 31.2 49.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.1 47.8 31.4
vertex 31.2 49.5 31.4
vertex 30.2 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 47.8 31.4
vertex 31.2 49.5 31.4
vertex 30.1 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 47.8 31.4
vertex 2.3 49.3 31.4
vertex 31.2 49.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 33.4 31.4
vertex 2.5 31.6 31.4
vertex 3.8 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.3 49.3 31.4
vertex 3.8 47.8 31.4
vertex 2.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.2 15.8 31.4
vertex 35.5 17.4 31.4
vertex 36.7 19.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.2 15.8 31.4
vertex 34.3 16.7 31.4
vertex 35.5 17.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.6 14.9 31.4
vertex 34.3 16.7 31.4
vertex 37.2 15.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.7 18.5 31.4
vertex 36.7 19.8 31.4
vertex 35.5 17.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.7 18.5 31.4
vertex 34.5 20.6 31.4
vertex 36.7 19.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 19.9 31.4
vertex 34.7 18.5 31.4
vertex 33.5 17.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.7 18.5 31.4
vertex 32.4 19.9 31.4
vertex 34.5 20.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.3 16.7 31.4
vertex 32.6 14.9 31.4
vertex 33.5 17.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 19.9 31.4
vertex 33.5 17.8 31.4
vertex 32.6 14.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.2 43.8 31.4
vertex 35.5 45.4 31.4
vertex 37.1 47.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.2 43.8 31.4
vertex 34.3 44.7 31.4
vertex 35.5 45.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 42.6 31.4
vertex 34.3 44.7 31.4
vertex 37.2 43.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 43.4 31.4
vertex 34.3 44.7 31.4
vertex 34.5 42.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.7 46.5 31.4
vertex 37.1 47.3 31.4
vertex 35.5 45.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.1 47.3 31.4
vertex 34.7 46.5 31.4
vertex 34.4 48.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 48.7 31.4
vertex 34.7 46.5 31.4
vertex 33.5 45.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.3 44.7 31.4
vertex 32.3 43.4 31.4
vertex 33.5 45.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.1 47.6 31.4
vertex 33.5 45.8 31.4
vertex 32.3 43.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.5 45.8 31.4
vertex 32.1 47.6 31.4
vertex 34.4 48.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.5 31.6 31.4
vertex 31.6 31.9 39
vertex 31 31.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.6 31.9 39
vertex 32.3 43.4 31.4
vertex 32.4 43.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 43.4 31.4
vertex 31.6 31.9 39
vertex 31.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.1 47.6 31.4
vertex 32 48 36
vertex 32.3 47.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32 48 36
vertex 32.1 47.6 31.4
vertex 31.9 49 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.2 49.5 31.4
vertex 31.9 49 36
vertex 32.1 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 49 36
vertex 31.2 49.5 31.4
vertex 31.9 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 49.3 39
vertex 30.8 49.5 33
vertex 30.9 49.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.2 49.5 31.4
vertex 30.8 49.5 33
vertex 31.9 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.2 49.5 31.4
vertex 3.5 49.6 33
vertex 30.8 49.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 49.6 33
vertex 31.2 49.5 31.4
vertex 2.3 49.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 49.6 33
vertex 2.3 49.3 31.4
vertex 3 49.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 49.5 33
vertex 2.3 49.3 31.4
vertex 2.3 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.5 31.6 31.4
vertex 2.3 49.3 39
vertex 2.3 49.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.3 49.3 39
vertex 2.5 31.6 31.4
vertex 2.5 31.7 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 47.8 31.4
vertex 3.8 33.4 42
vertex 3.9 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 33.4 42
vertex 3.8 47.8 31.4
vertex 3.9 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 47.8 42
vertex 3.8 47.8 31.4
vertex 30.1 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 47.8 31.4
vertex 30.2 47.8 42
vertex 3.9 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 33.4 31.4
vertex 30.2 47.8 42
vertex 30.1 47.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 47.8 42
vertex 30.2 33.4 31.4
vertex 30.2 33.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 33.4 42
vertex 30.2 33.4 31.4
vertex 3.9 33.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 33.4 31.4
vertex 3.8 33.4 42
vertex 30.2 33.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 13.9 39
vertex -2.5 31.6 31.4
vertex -2.6 31.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.5 31.6 31.4
vertex -2.3 13.9 39
vertex -2.3 14.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 31.6 31.4
vertex -31.6 31.3 39
vertex -31 31.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 19.4 31.4
vertex -31.6 31.3 39
vertex -31.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.6 31.3 39
vertex -32.1 19.4 31.4
vertex -32.4 19.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 15.8 39
vertex -32.2 15.6 31.4
vertex -31.6 13.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.2 13.7 31.4
vertex -31.6 13.8 39
vertex -32.2 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.2 13.7 31.4
vertex -30.5 13.6 33.8
vertex -31.6 13.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.2 13.7 31.4
vertex -3.5 13.6 33.8
vertex -30.5 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 13.6 33.8
vertex -31.2 13.7 31.4
vertex -3.5 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 14.1 31.4
vertex -3.5 13.6 33.8
vertex -3.5 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 13.6 33.8
vertex -2.3 14.1 31.4
vertex -2.3 13.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 29.8 31.4
vertex -30.2 15.4 42
vertex -30.1 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 15.4 42
vertex -30.2 29.8 31.4
vertex -30.2 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 29.8 42
vertex -30.2 29.8 31.4
vertex -3.9 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 29.8 31.4
vertex -3.8 29.8 42
vertex -30.2 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.6 16 31.4
vertex -3.8 29.8 42
vertex -3.9 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 29.8 42
vertex -3.6 16 31.4
vertex -3.7 15.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 15.5 31.4
vertex -3.7 15.9 42
vertex -3.6 16 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 15.9 42
vertex -3.9 15.5 31.4
vertex -3.9 15.5 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 15.5 38
vertex -3.7 15.8 42
vertex -3.7 15.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 15.8 42
vertex -3.9 15.5 38
vertex -3.9 15.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 15.5 31.4
vertex -4.3 15.3 42
vertex -3.9 15.5 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.3 15.3 42
vertex -3.9 15.5 31.4
vertex -4.4 15.2 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 15.5 38
vertex -4.2 15.3 42
vertex -3.9 15.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 15.3 42
vertex -3.9 15.5 38
vertex -4.3 15.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 15.4 42
vertex -4.4 15.2 31.4
vertex -30.1 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.4 15.2 31.4
vertex -30.2 15.4 42
vertex -4.3 15.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.1 13.5 39
vertex 31.7 13.9 31.4
vertex 32.2 15.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.6 14.9 31.4
vertex 32.2 15.6 39
vertex 31.7 13.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.1 19.4 39
vertex 31.5 31.6 31.4
vertex 31.6 31.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.5 31.6 31.4
vertex 32.1 19.4 39
vertex 32.4 19.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.6 31.9 39
vertex 31.5 31.6 31.4
vertex 31 31.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.5 31.6 31.4
vertex 1.8 30.9 39
vertex 2.5 31.7 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 14.1 31.4
vertex 1.8 30.9 39
vertex 2.5 31.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.8 30.9 39
vertex 2.2 14.1 31.4
vertex 2.3 13.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 14.1 31.4
vertex 3.5 13.6 33.8
vertex 2.3 13.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 13.6 31.4
vertex 3.5 13.6 33.8
vertex 2.2 14.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 13.6 31.4
vertex 31.4 13.6 33.8
vertex 3.5 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.4 13.6 33.8
vertex 3.5 13.6 31.4
vertex 31.7 13.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.4 13.6 33.8
vertex 31.7 13.9 31.4
vertex 31.1 13.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 15.3 38
vertex 4.2 15.3 42
vertex 4.6 15.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 15.3 38
vertex 3.9 15.5 42
vertex 4.2 15.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 15.5 42
vertex 4.2 15.3 38
vertex 4 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 15.5 42
vertex 3.7 15.8 38
vertex 3.7 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.7 15.8 38
vertex 3.9 15.5 42
vertex 4 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.7 15.8 38
vertex 3.6 16.2 31.4
vertex 3.6 16.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 16.2 31.4
vertex 3.7 15.8 38
vertex 4 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 16.2 42
vertex 3.7 15.8 42
vertex 3.7 15.8 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 29.8 31.4
vertex 3.6 16.2 42
vertex 3.6 16.2 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 16.2 42
vertex 3.8 29.8 31.4
vertex 3.8 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 29.8 42
vertex 3.8 29.8 31.4
vertex 30.1 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 29.8 31.4
vertex 30.2 29.8 42
vertex 3.8 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 15.4 31.4
vertex 30.2 29.8 42
vertex 30.1 29.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 29.8 42
vertex 30.2 15.4 31.4
vertex 30.2 15.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 15.3 38
vertex 30.2 15.4 31.4
vertex 4 15.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 15.4 31.4
vertex 4.6 15.2 42
vertex 30.2 15.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.6 15.2 42
vertex 30.2 15.4 31.4
vertex 4.2 15.3 38
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.4 19.9 39
vertex -32.1 19.4 31.4
vertex -35.1 20.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 14.5 31.4
vertex -32.1 15.8 39
vertex -34.5 14.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 15.8 39
vertex -34.4 14.5 31.4
vertex -32.2 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.7 14.4 33.8
vertex -34.4 14.5 31.4
vertex -34.5 14.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.4 19.9 39
vertex -35.2 20.7 33.8
vertex -34.4 20.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 20.7 31.4
vertex -35.2 20.7 33.8
vertex -32.4 19.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.7 17 31.4
vertex -35.2 20.7 33.8
vertex -35.1 20.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 20.7 33.8
vertex -37.7 17 31.4
vertex -37.6 17.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 17.4 33.8
vertex -37.7 17 31.4
vertex -34.7 14.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.7 14.4 33.8
vertex -37.7 17 31.4
vertex -34.4 14.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.7 47.8 33.8
vertex -37.7 45 31.4
vertex -37.5 45.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 47.9 39
vertex -32.2 47.7 31.4
vertex -35.1 48.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 42.5 31.4
vertex -32.1 43.8 39
vertex -34.3 42.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 43.8 39
vertex -34.4 42.5 31.4
vertex -32.1 43.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 42.5 31.4
vertex -34.4 42.6 33.8
vertex -36.7 43.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 42.6 33.8
vertex -34.4 42.5 31.4
vertex -34.3 42.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 48.7 31.4
vertex -36.7 47.8 33.8
vertex -34.4 48.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.7 45 31.4
vertex -36.7 47.8 33.8
vertex -35.1 48.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 47.9 39
vertex -34.4 48.6 33.8
vertex -34.4 48.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 48.7 31.4
vertex -34.4 48.6 33.8
vertex -32.3 47.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 45.6 33.8
vertex -37.7 45 31.4
vertex -36.7 43.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.7 43.4 33.8
vertex -37.7 45 31.4
vertex -34.4 42.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.7 17 33.8
vertex 36.7 19.8 31.4
vertex 36.6 19.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.7 19.8 31.4
vertex 37.7 17 33.8
vertex 37.2 15.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.7 19.8 31.4
vertex 35.6 20.4 33.8
vertex 36.6 19.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.2 15.8 31.4
vertex 37.7 17 33.8
vertex 34.6 14.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.6 14.9 31.4
vertex 34.6 14.3 33.8
vertex 34.5 14.2 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.7 19.8 31.4
vertex 34.5 20.6 33.8
vertex 35.6 20.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 20.6 33.8
vertex 36.7 19.8 31.4
vertex 34.5 20.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 20.6 33.8
vertex 34.5 20.6 31.4
vertex 34.4 20.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 19.9 31.4
vertex 34.4 20.6 33.8
vertex 34.5 20.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 20.6 33.8
vertex 32.4 19.9 31.4
vertex 34.3 20.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 14.3 33.8
vertex 32.6 14.9 31.4
vertex 37.2 15.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 19.9 31.4
vertex 32.1 19.4 39
vertex 34.3 20.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.6 14.9 31.4
vertex 34.5 14.2 39
vertex 32.2 15.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.1 47.3 31.4
vertex 37.4 46.8 33.8
vertex 37.2 43.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.1 47.3 31.4
vertex 35.2 48.6 33.8
vertex 37.4 46.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.2 48.6 33.8
vertex 37.1 47.3 31.4
vertex 34.4 48.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.2 43.8 31.4
vertex 36.6 43.5 33.8
vertex 35.6 42.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.6 43.5 33.8
vertex 37.2 43.8 31.4
vertex 37.3 44.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 43.3 39
vertex 34.4 42.6 33.8
vertex 34.4 42.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 43.4 31.4
vertex 34.4 42.6 33.8
vertex 32.4 43.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 42.6 31.4
vertex 34.4 42.6 33.8
vertex 32.3 43.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 42.6 33.8
vertex 34.5 42.6 31.4
vertex 34.5 42.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.2 48.6 33.8
vertex 34.4 48.7 31.4
vertex 34.4 48.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 48.6 33.8
vertex 32.3 47.9 39
vertex 34.4 48.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 48.6 33.8
vertex 34.4 48.7 31.4
vertex 32.3 47.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 47.9 39
vertex 34.4 48.7 31.4
vertex 32.1 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 44.5 33.8
vertex 37.2 43.8 31.4
vertex 37.4 46.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 42.6 31.4
vertex 35.6 42.8 33.8
vertex 34.5 42.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.6 42.8 33.8
vertex 34.5 42.6 31.4
vertex 37.2 43.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 48.6 39
vertex -31.8 49.3 39
vertex -32.3 47.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.8 49.3 39
vertex -34.4 48.6 39
vertex -32.3 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 61.5 39
vertex -34.4 48.6 39
vertex -32.3 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 157.9 39
vertex -32.3 145.5 39
vertex -34.4 48.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 145.5 39
vertex -34.4 157.9 39
vertex -32.3 157.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 39
vertex -34.4 157.9 39
vertex -34.1 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 158.4 39
vertex -34.4 157.9 39
vertex -34.3 158.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 39
vertex -32.3 157.8 39
vertex -34.4 157.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.3 158.3 39
vertex -34.4 157.9 39
vertex -34.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 61.5 39
vertex -31.1 145.5 39
vertex -31.1 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.1 145.5 39
vertex -32.3 61.5 39
vertex -32.3 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.1 61.5 39
vertex -30.9 157.5 39
vertex -30.9 49.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.1 145.5 39
vertex -30.9 157.5 39
vertex -31.1 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.9 49.5 39
vertex -31.8 49.3 39
vertex -31.1 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31 158 39
vertex -30.9 157.5 39
vertex -31.1 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.9 157.5 39
vertex 18.9 157.8 39
vertex 31 157.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.9 157.8 39
vertex -18.9 157.8 39
vertex 18.9 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.9 157.5 39
vertex -18.9 157.8 39
vertex 18.9 157.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.9 157.5 39
vertex -18.9 157.8 39
vertex 30.9 157.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.9 157.8 39
vertex -30.9 157.5 39
vertex -31 158 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.1 61.5 39
vertex 32.3 145.5 39
vertex 32.3 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 145.5 39
vertex 31.1 61.5 39
vertex 31.1 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.9 49.5 39
vertex 31.1 61.5 39
vertex 31.9 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.1 61.5 39
vertex 30.9 49.5 39
vertex 31.1 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.9 157.5 39
vertex 31.1 145.5 39
vertex 30.9 49.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.1 145.5 39
vertex 30.9 157.5 39
vertex 31 157.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 145.5 39
vertex 34.4 157.9 39
vertex 34.4 48.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 158.1 39
vertex 34.4 157.9 39
vertex 32.3 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 157.9 39
vertex 32.4 158.1 39
vertex 34.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 49.3 39
vertex 34.4 48.6 39
vertex 32.3 47.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 48.6 39
vertex 31.9 49.3 39
vertex 32.3 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 145.5 39
vertex 34.4 48.6 39
vertex 32.3 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 158.1 39
vertex 32.4 158.1 39
vertex 34.3 158.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.3 158.3 39
vertex 32.4 158.1 39
vertex 34.1 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.9 158.4 39
vertex -18.9 157.8 39
vertex -18.9 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.3 30 39
vertex 1.8 30.9 39
vertex 2.3 13.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 32.9 39
vertex 2.5 31.7 39
vertex 1.8 30.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 13.9 39
vertex -0.3 30 39
vertex 2.3 13.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.6 31.6 39
vertex -0.3 30 39
vertex -2.3 13.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.5 31.7 39
vertex 0.9 32.9 39
vertex 2.3 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 32.9 39
vertex -1.7 32.2 39
vertex -2.3 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.3 30 39
vertex -2.6 31.6 39
vertex -1.7 32.2 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 32.9 39
vertex -2.3 49.3 39
vertex 2.3 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 139.9 39
vertex 28.3 55.6 39
vertex 28.3 139.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 55.6 39
vertex -28.3 139.9 39
vertex -28.3 55.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.6 13.8 39
vertex -34.5 14.3 39
vertex -32.1 15.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.5 14.3 39
vertex -31.6 13.8 39
vertex -34.1 13.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 20.6 39
vertex -31.6 31.3 39
vertex -32.4 19.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.6 31.3 39
vertex -34.3 42.6 39
vertex -32.1 43.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.3 42.6 39
vertex -31.6 31.3 39
vertex -34.4 20.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.3 20.6 39
vertex 31.6 31.9 39
vertex 34.4 42.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.6 31.9 39
vertex 34.3 20.6 39
vertex 32.1 19.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 42.6 39
vertex 31.6 31.9 39
vertex 32.4 43.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.2 15.6 39
vertex 34.5 14.2 39
vertex 31.1 13.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.1 48 36
vertex -31.8 49.3 39
vertex -31.8 49 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.8 49.3 39
vertex -32.1 48 36
vertex -32.3 47.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 158.2 36
vertex -31 158 39
vertex -32.3 157.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31 158 39
vertex -32.3 158.2 36
vertex -31 158.2 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 47.9 39
vertex 31.9 49 36
vertex 31.9 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 49 36
vertex 32.3 47.9 39
vertex 32 48 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 158.2 36
vertex 32.4 158.1 39
vertex 31 157.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.4 158.1 39
vertex 31 158.2 36
vertex 32.3 158.2 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.8 49.3 39
vertex -31.5 61.5 36
vertex -31.1 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 61.5 36
vertex -31.8 49.3 39
vertex -31.9 49.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.9 49.5 36
vertex -32.3 61.5 39
vertex -31.5 61.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 61.5 39
vertex -31.9 49.5 36
vertex -31.8 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 61.5 36
vertex -32.3 61.5 39
vertex -31.1 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.1 145.5 39
vertex -31.5 157.5 36
vertex -31 158 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 157.5 36
vertex -31.1 145.5 39
vertex -31.9 145.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.9 145.5 36
vertex -32.3 157.8 39
vertex -31.5 157.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.3 157.8 39
vertex -31.9 145.5 36
vertex -32.3 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 157.5 36
vertex -32.3 157.8 39
vertex -31 158 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.9 145.5 36
vertex -31.1 145.5 39
vertex -32.3 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.9 157.8 39
vertex -18.9 158.3 36
vertex -18.9 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31 158.2 36
vertex -18.9 157.8 39
vertex -31 158 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.9 157.8 39
vertex -31 158.2 36
vertex -18.9 158.3 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 49.3 39
vertex 31.9 61.5 36
vertex 32.3 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 61.5 36
vertex 31.9 49.3 39
vertex 31.5 49.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.5 49.5 36
vertex 31.1 61.5 39
vertex 31.9 61.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.1 61.5 39
vertex 31.5 49.5 36
vertex 31.9 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 61.5 36
vertex 31.1 61.5 39
vertex 32.3 61.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 145.5 39
vertex 31.9 157.5 36
vertex 32.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 157.5 36
vertex 32.3 145.5 39
vertex 31.5 145.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.5 145.5 36
vertex 31 157.9 39
vertex 31.9 157.5 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 157.9 39
vertex 31.5 145.5 36
vertex 31.1 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.9 157.5 36
vertex 31 157.9 39
vertex 32.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.5 145.5 36
vertex 32.3 145.5 39
vertex 31.1 145.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 158.2 36
vertex 18.9 157.8 36
vertex 18.9 158.4 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.9 157.8 36
vertex 18.9 158.4 39
vertex 18.9 158.4 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.9 158.4 39
vertex 18.9 157.8 36
vertex 18.9 157.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.9 157.8 36
vertex 31 157.9 39
vertex 18.9 157.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 157.9 39
vertex 18.9 157.8 36
vertex 31 158.2 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.3 140.3 29.8
vertex -41 140.2 33.8
vertex -42.2 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 143.5 33.8
vertex -37.8 144.8 29.8
vertex -39.1 146.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.1 146.4 33.8
vertex -37.8 144.8 29.8
vertex -40.5 146.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.7 141.2 33.8
vertex -38.6 141.1 29.8
vertex -38 142.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.6 141.1 29.8
vertex -38.7 141.2 33.8
vertex -39.8 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.3 144 33.8
vertex -44.3 143 29.8
vertex -44 142.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.8 146.3 33.8
vertex -43.4 145.9 29.8
vertex -44.3 144 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 143.7 29.8
vertex -37.8 144.8 29.8
vertex -38.6 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.6 141.1 29.8
vertex -40.9 142.3 29.8
vertex -39.8 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.3 140.3 29.8
vertex -40.9 142.3 29.8
vertex -38.6 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 142.3 29.8
vertex -42.3 140.3 29.8
vertex -42.1 143.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 144.8 29.8
vertex -39.8 143.7 29.8
vertex -40.5 146.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 144.7 29.8
vertex -40.5 146.8 29.8
vertex -39.8 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.4 145.9 29.8
vertex -41.2 144.7 29.8
vertex -42.1 143.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 144.7 29.8
vertex -43.4 145.9 29.8
vertex -40.5 146.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.3 143 29.8
vertex -42.1 143.4 29.8
vertex -42.3 140.3 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.1 143.4 29.8
vertex -44.3 143 29.8
vertex -43.4 145.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 142.3 33.8
vertex -37.8 144.8 29.8
vertex -37.8 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 144.8 29.8
vertex -38 142.3 33.8
vertex -38.6 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.3 143 29.8
vertex -44.3 144 33.8
vertex -43.4 145.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.5 146.8 29.8
vertex -42.8 146.3 33.8
vertex -39.1 146.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.8 146.3 33.8
vertex -40.5 146.8 29.8
vertex -43.4 145.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.3 140.3 29.8
vertex -44 142.3 33.8
vertex -44.3 143 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 142.3 33.8
vertex -42.3 140.3 29.8
vertex -43.3 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.3 140.3 29.8
vertex -39.8 140.5 33.8
vertex -41 140.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 140.5 33.8
vertex -42.3 140.3 29.8
vertex -38.6 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.3 140.3 29.8
vertex -42.2 140.5 33.8
vertex -43.3 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.2 143.5 33.8
vertex 44 145.5 29.8
vertex 43.7 145.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 145.5 29.8
vertex 41.2 146.9 33.8
vertex 43.7 145.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 143.5 33.8
vertex 37.8 142.2 29.8
vertex 38 142.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.4 141.1 29.8
vertex 43.3 141.2 33.8
vertex 42.2 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.5 140.2 29.8
vertex 41 140.2 33.8
vertex 39.8 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.2 146.9 33.8
vertex 44 145.5 29.8
vertex 39.1 146.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.1 146.4 29.8
vertex 38.2 145.3 33.8
vertex 41.2 146.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 141.2 33.8
vertex 43.4 141.1 29.8
vertex 44 142.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 142.3 33.8
vertex 44 145.5 29.8
vertex 44.2 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 145.5 29.8
vertex 44 142.3 33.8
vertex 43.4 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38 142.3 33.8
vertex 37.8 142.2 29.8
vertex 38.7 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.5 140.2 29.8
vertex 42.2 140.5 33.8
vertex 41 140.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 140.5 33.8
vertex 40.5 140.2 29.8
vertex 43.4 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 142.2 29.8
vertex 38.2 145.3 33.8
vertex 39.1 146.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.2 145.3 33.8
vertex 37.8 142.2 29.8
vertex 37.8 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 143.7 29.8
vertex 44 145.5 29.8
vertex 43.4 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.4 141.1 29.8
vertex 41.1 142.3 29.8
vertex 42.2 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.5 140.2 29.8
vertex 41.1 142.3 29.8
vertex 43.4 141.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.1 142.3 29.8
vertex 37.8 142.2 29.8
vertex 39.9 143.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 142.2 29.8
vertex 41.1 142.3 29.8
vertex 40.5 140.2 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 144.7 29.8
vertex 44 145.5 29.8
vertex 42.2 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 144.7 29.8
vertex 39.1 146.4 29.8
vertex 44 145.5 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.1 146.4 29.8
vertex 40.8 144.7 29.8
vertex 39.9 143.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.9 143.4 29.8
vertex 37.8 142.2 29.8
vertex 39.1 146.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 142.2 29.8
vertex 39.8 140.5 33.8
vertex 38.7 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.8 140.5 33.8
vertex 37.8 142.2 29.8
vertex 40.5 140.2 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 60.1 33.8
vertex -44 61.5 29.8
vertex -39.1 60.6 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 64.7 33.8
vertex -37.8 64.8 29.8
vertex -38.7 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 63.5 33.8
vertex -37.8 64.8 29.8
vertex -38 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 64.8 29.8
vertex -39.8 66.5 33.8
vertex -38.7 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 66.5 33.8
vertex -37.8 64.8 29.8
vertex -40.5 66.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.5 66.8 29.8
vertex -41 66.8 33.8
vertex -39.8 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.1 60.6 29.8
vertex -38.2 61.7 33.8
vertex -41.2 60.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.4 65.9 29.8
vertex -43.3 65.8 33.8
vertex -42.2 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.2 63.5 33.8
vertex -44 61.5 29.8
vertex -44 62.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 65.8 33.8
vertex -43.4 65.9 29.8
vertex -44 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 63.7 29.8
vertex -37.8 64.8 29.8
vertex -39.1 60.6 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.1 60.6 29.8
vertex -40.9 62.3 29.8
vertex -39.8 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 61.5 29.8
vertex -40.9 62.3 29.8
vertex -39.1 60.6 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 62.3 29.8
vertex -44 61.5 29.8
vertex -42.1 63.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 64.8 29.8
vertex -39.8 63.7 29.8
vertex -40.5 66.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 64.7 29.8
vertex -40.5 66.8 29.8
vertex -39.8 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.4 65.9 29.8
vertex -41.2 64.7 29.8
vertex -42.1 63.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 64.7 29.8
vertex -43.4 65.9 29.8
vertex -40.5 66.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.1 63.4 29.8
vertex -44 61.5 29.8
vertex -43.4 65.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.2 61.7 33.8
vertex -37.8 64.8 29.8
vertex -37.8 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 64.8 29.8
vertex -38.2 61.7 33.8
vertex -39.1 60.6 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 61.5 29.8
vertex -44 64.7 33.8
vertex -43.4 65.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 64.7 33.8
vertex -44 61.5 29.8
vertex -44.2 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.5 66.8 29.8
vertex -42.2 66.5 33.8
vertex -41 66.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.2 66.5 33.8
vertex -40.5 66.8 29.8
vertex -43.4 65.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 61.5 29.8
vertex -41.2 60.1 33.8
vertex -43.3 61.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 62.3 33.8
vertex -44 61.5 29.8
vertex -43.3 61.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 64.7 33.8
vertex 44.2 64.8 29.8
vertex 43.3 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.2 63.5 33.8
vertex 44.2 64.8 29.8
vertex 44 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.2 64.8 29.8
vertex 42.2 66.5 33.8
vertex 43.3 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 66.5 33.8
vertex 44.2 64.8 29.8
vertex 41.5 66.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 63.5 33.8
vertex 37.8 62.2 29.8
vertex 39.1 60.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.7 65.8 33.8
vertex 38.6 65.9 29.8
vertex 38 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.5 66.8 29.8
vertex 41 66.8 33.8
vertex 42.2 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.5 66.8 29.8
vertex 39.8 66.5 33.8
vertex 41 66.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.8 66.5 33.8
vertex 41.5 66.8 29.8
vertex 38.6 65.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.4 61.1 33.8
vertex 44.2 64.8 29.8
vertex 44.2 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.2 64.8 29.8
vertex 43.4 61.1 33.8
vertex 43.4 61.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.5 60.2 29.8
vertex 43.4 61.1 33.8
vertex 39.1 60.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.4 61.1 33.8
vertex 40.5 60.2 29.8
vertex 43.4 61.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 62.2 29.8
vertex 38 64.7 33.8
vertex 38.6 65.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38 64.7 33.8
vertex 37.8 62.2 29.8
vertex 37.8 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.6 65.9 29.8
vertex 38.7 65.8 33.8
vertex 39.8 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 63.7 29.8
vertex 44.2 64.8 29.8
vertex 43.4 61.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.4 61.1 29.8
vertex 41.1 62.3 29.8
vertex 42.2 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.5 60.2 29.8
vertex 41.1 62.3 29.8
vertex 43.4 61.1 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.1 62.3 29.8
vertex 37.8 62.2 29.8
vertex 39.9 63.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 62.2 29.8
vertex 41.1 62.3 29.8
vertex 40.5 60.2 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.2 64.8 29.8
vertex 42.2 63.7 29.8
vertex 41.5 66.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 64.7 29.8
vertex 41.5 66.8 29.8
vertex 42.2 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.6 65.9 29.8
vertex 40.8 64.7 29.8
vertex 39.9 63.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 64.7 29.8
vertex 38.6 65.9 29.8
vertex 41.5 66.8 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.9 63.4 29.8
vertex 37.8 62.2 29.8
vertex 38.6 65.9 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.1 60.6 33.8
vertex 37.8 62.2 29.8
vertex 40.5 60.2 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 35 27
vertex -37.3 45 22
vertex -37.3 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 45 22
vertex -37.3 35 27
vertex -37.3 35 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 35 22
vertex -37.3 45 22
vertex -37.3 35 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 45 22
vertex -43.3 35 22
vertex -43.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 45 27
vertex -37.3 35 27
vertex -37.3 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 35 27
vertex -43.2 45 27
vertex -43.2 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 45 27
vertex -43.3 45 22
vertex -43.2 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 45 22
vertex -43.3 45 22
vertex -37.3 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 35 22
vertex -37.3 35 27
vertex -43.2 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 35 22
vertex -37.3 35 22
vertex -37.3 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 125 27
vertex -37.3 135 22
vertex -37.3 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 135 22
vertex -37.3 125 27
vertex -37.3 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 125 22
vertex -37.3 135 22
vertex -37.3 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 135 22
vertex -43.3 125 22
vertex -43.3 135 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 135 27
vertex -37.3 125 27
vertex -37.3 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 125 27
vertex -43.2 135 27
vertex -43.2 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 135 27
vertex -43.3 135 22
vertex -43.2 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 135 22
vertex -43.3 135 22
vertex -37.3 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 125 22
vertex -37.3 125 27
vertex -43.2 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 125 22
vertex -43.2 125 22
vertex -43.3 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 125 22
vertex -37.3 125 22
vertex -37.3 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 35 22
vertex 43.3 45 22
vertex 43.3 35 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 45 22
vertex 37.3 35 22
vertex 37.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 45 27
vertex 43.2 35 27
vertex 43.2 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 35 27
vertex 37.3 45 27
vertex 37.3 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 35 22
vertex 37.3 45 27
vertex 37.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 45 27
vertex 37.3 35 22
vertex 37.3 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 45 22
vertex 37.3 45 27
vertex 43.2 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 45 22
vertex 43.2 45 22
vertex 43.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 45 22
vertex 37.3 45 22
vertex 37.3 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 35 27
vertex 43.3 35 22
vertex 43.2 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 35 22
vertex 43.3 35 22
vertex 37.3 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 125 22
vertex 43.3 135 22
vertex 43.3 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 135 22
vertex 37.3 125 22
vertex 37.3 135 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 135 27
vertex 43.2 125 27
vertex 43.2 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 125 27
vertex 37.3 135 27
vertex 37.3 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 125 22
vertex 37.3 135 27
vertex 37.3 135 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 135 27
vertex 37.3 125 22
vertex 37.3 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 135 22
vertex 37.3 135 27
vertex 43.2 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 135 22
vertex 37.3 135 22
vertex 37.3 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 125 27
vertex 43.3 125 22
vertex 43.2 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 125 22
vertex 43.3 125 22
vertex 37.3 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 0 6
vertex 37 0 19
vertex 35 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 0 19
vertex 35 0 6
vertex 37 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 0 6
vertex 33 0 19
vertex 31 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 0 19
vertex 31 0 6
vertex 33 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 0 6
vertex 29 0 19
vertex 27 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 0 19
vertex 27 0 6
vertex 29 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 0 6
vertex 25 0 19
vertex 23 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 0 19
vertex 23 0 6
vertex 25 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 0 6
vertex 21 0 19
vertex 19 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 0 19
vertex 19 0 6
vertex 21 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 0 6
vertex 17 0 19
vertex 15 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 0 19
vertex 15 0 6
vertex 17 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 0 6
vertex 13 0 19
vertex 11 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 0 19
vertex 11 0 6
vertex 13 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 0 6
vertex 9 0 19
vertex 7 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 0 19
vertex 7 0 6
vertex 9 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 0 6
vertex 5 0 19
vertex 3 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 0 19
vertex 3 0 6
vertex 5 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 0 13.2
vertex -30 0 19
vertex -26.7 0 13.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 0 6
vertex -26.7 0 13.2
vertex -30 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 0 13.2
vertex -30 0 6
vertex -26.7 0 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 0 9.2
vertex -30 0 6
vertex -17.3 0 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 0 6
vertex -32 0 19
vertex -34 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 0 19
vertex -34 0 6
vertex -32 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 0 6
vertex -36 0 19
vertex -38 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 0 19
vertex -38 0 6
vertex -36 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 6
vertex -40 0 19
vertex -42 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 6
vertex -40 0 6
vertex -40 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 0
vertex -40 0 6
vertex -42 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 0 6
vertex -42 0 0
vertex -38 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 0 6
vertex -42 0 0
vertex -36 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 0 6
vertex -42 0 0
vertex -34 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 0 6
vertex -42 0 0
vertex -32 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 0 6
vertex -42 0 0
vertex -30 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 0 6
vertex -42 0 0
vertex 1 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 0 0
vertex 1 0 6
vertex -42 0 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 0 6
vertex 42 0 0
vertex 3 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 0 6
vertex 42 0 0
vertex 5 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 0 6
vertex 42 0 0
vertex 7 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 0 6
vertex 42 0 0
vertex 9 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 0 6
vertex 42 0 0
vertex 11 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 0 6
vertex 42 0 0
vertex 13 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 0 6
vertex 42 0 0
vertex 15 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 0 6
vertex 42 0 0
vertex 17 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 0 6
vertex 42 0 0
vertex 19 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 0 6
vertex 42 0 0
vertex 21 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 0 6
vertex 42 0 0
vertex 23 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 0 6
vertex 42 0 0
vertex 25 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 0 6
vertex 42 0 0
vertex 27 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 0 6
vertex 42 0 0
vertex 29 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 0 6
vertex 42 0 0
vertex 31 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 0 6
vertex 42 0 0
vertex 33 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 0 6
vertex 42 0 0
vertex 35 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 0 6
vertex 42 0 0
vertex 37 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 0 19
vertex -42 0 42
vertex -42 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 0 19
vertex -42 0 42
vertex -40 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 0 19
vertex -42 0 42
vertex -38 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 0 19
vertex -42 0 42
vertex -36 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 0 19
vertex -42 0 42
vertex -34 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 0 19
vertex -42 0 42
vertex -32 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 0 19
vertex -42 0 42
vertex -30 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 42
vertex 1 0 19
vertex 42 0 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 0 19
vertex 42 0 42
vertex 1 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 0 19
vertex 42 0 42
vertex 3 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 0 19
vertex 42 0 42
vertex 5 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 0 19
vertex 42 0 42
vertex 7 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 0 19
vertex 42 0 42
vertex 9 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 0 19
vertex 42 0 42
vertex 11 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 0 19
vertex 42 0 42
vertex 13 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 0 19
vertex 42 0 42
vertex 15 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 0 19
vertex 42 0 42
vertex 17 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 0 19
vertex 42 0 42
vertex 19 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 0 19
vertex 42 0 42
vertex 21 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 0 19
vertex 42 0 42
vertex 23 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 0 19
vertex 42 0 42
vertex 25 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 0 19
vertex 42 0 42
vertex 27 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 0 19
vertex 42 0 42
vertex 29 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 0 19
vertex 42 0 42
vertex 31 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 0 19
vertex 42 0 42
vertex 33 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 0 19
vertex 42 0 42
vertex 35 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 0 19
vertex 42 0 42
vertex 37 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 0 0
vertex 39 0 19
vertex 39 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 0 19
vertex 42 0 0
vertex 42 0 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 0 6
vertex 42 0 0
vertex 39 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 0 19
vertex -17.3 0 13.2
vertex 1 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 0 6
vertex -17.3 0 13.2
vertex -17.3 0 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 0 6
vertex -17.3 0 9.2
vertex -30 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 0 13.2
vertex 1 0 6
vertex 1 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 42
vertex 46.5 170.5 0
vertex 46.4 170.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46.5 170.5 0
vertex 48 166 42
vertex 48 166 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 0 0
vertex 46.5 1.5 42
vertex 42 0 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46.5 1.5 42
vertex 42 0 0
vertex 46.4 1.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 166 0
vertex -46.5 170.5 42
vertex -46.4 170.4 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -46.5 170.5 42
vertex -48 166 0
vertex -48 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.3 0.5 42
vertex -44 0.4 19
vertex -42 0 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.3 0.8 0
vertex -44 0.4 19
vertex -44.3 0.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 0.4 19
vertex -45.3 0.8 0
vertex -44 0.4 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 0
vertex -44 0.4 6
vertex -45.3 0.8 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 0.4 6
vertex -42 0 0
vertex -42 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 42
vertex -44 0.4 19
vertex -42 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.5 172 18.1
vertex -42 172 42
vertex -15.6 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -15.6 172 16.6
vertex -26.5 172 11.7
vertex -30.5 172 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.1 172 9.5
vertex -26.5 172 11.7
vertex -15.6 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.1 172 9.5
vertex -29.5 172 6.8
vertex -26.5 172 11.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -12 172 5.7
vertex -29.5 172 6.8
vertex -17.1 172 9.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -12 172 5.7
vertex -42 172 0
vertex -29.5 172 6.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.5 172 18.1
vertex -42 172 42
vertex 6.4 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.4 172 16.6
vertex -4.7 172 13
vertex -8.5 172 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.9 172 9.5
vertex -4.7 172 13
vertex 6.4 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.9 172 9.5
vertex -5.8 172 8.5
vertex -4.7 172 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 8.6 172 6.2
vertex -5.8 172 8.5
vertex 4.9 172 9.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 8.6 172 6.2
vertex -8.6 172 6.2
vertex -5.8 172 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 172 5.8
vertex -8.6 172 6.2
vertex 8.6 172 6.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.6 172 6.2
vertex 11 172 5.8
vertex -12 172 5.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13.5 172 18.1
vertex 42 172 42
vertex 31.5 172 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 172 14.5
vertex 13.5 172 18.1
vertex 31.5 172 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 172 14.5
vertex 17.5 172 11.7
vertex 13.5 172 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.7 172 8.4
vertex 17.5 172 11.7
vertex 27 172 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.7 172 8.4
vertex 14.5 172 6.8
vertex 17.5 172 11.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32 172 5.7
vertex 14.5 172 6.8
vertex 27.7 172 8.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32 172 5.7
vertex 42 172 0
vertex 14.5 172 6.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 42
vertex 36.6 172 17.3
vertex 31.5 172 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 42
vertex 39.3 172 13
vertex 36.6 172 17.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.5 172 6.8
vertex 42 172 0
vertex 11 172 5.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 172 5.8
vertex 42 172 0
vertex -12 172 5.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 172 0
vertex -12 172 5.7
vertex 42 172 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 172 7.4
vertex 42 172 0
vertex 32 172 5.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.3 172 13
vertex 42 172 0
vertex 37.6 172 7.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 0
vertex 39.3 172 13
vertex 42 172 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.4 172 16.6
vertex 42 172 42
vertex 13.5 172 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 42
vertex 6.4 172 16.6
vertex -42 172 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -15.6 172 16.6
vertex -42 172 42
vertex -8.5 172 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.5 172 17.2
vertex -42 172 42
vertex -30.5 172 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.2 172 13.5
vertex -42 172 42
vertex -36.5 172 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.2 172 13.5
vertex -42 172 0
vertex -42 172 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.3 172 8.4
vertex -42 172 0
vertex -39.2 172 13.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 172 5.7
vertex -42 172 0
vertex -38.3 172 8.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.5 172 6.8
vertex -42 172 0
vertex -34 172 5.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 166 0
vertex -48 131.8 24.9
vertex -48 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 166 0
vertex -48 130.7 22.8
vertex -48 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 166 0
vertex -48 129.3 22.9
vertex -48 130.7 22.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.4 23.8
vertex -48 41.7 24.5
vertex -48 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.6 23.8
vertex -48 128.4 23.8
vertex -48 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.2 23.3
vertex -48 128.8 23.3
vertex -48 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -47.9 4.7 0
vertex -48 129.3 22.9
vertex -48 166 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.4 23.8
vertex -48 41.6 23.8
vertex -48 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.8 23.3
vertex -48 41.2 23.3
vertex -48 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 129.3 22.9
vertex -48 39.6 22.7
vertex -48 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 129.3 22.9
vertex -47.9 4.7 0
vertex -48 39.6 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 39.6 22.7
vertex -47.9 4.7 0
vertex -48 38.2 24.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 130.4 26.2
vertex -48 166 42
vertex -48 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 129.3 26.1
vertex -48 166 42
vertex -48 130.4 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.7 24.5
vertex -48 128.4 25.2
vertex -48 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.6 25.2
vertex -48 128.4 25.2
vertex -48 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.4 25.2
vertex -48 41.6 25.2
vertex -48 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.2 25.7
vertex -48 128.8 25.7
vertex -48 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.8 25.7
vertex -48 41.2 25.7
vertex -48 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 39.6 26.3
vertex -48 129.3 26.1
vertex -48 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -47.9 3.7 42
vertex -48 129.3 26.1
vertex -48 39.6 26.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -47.9 3.7 42
vertex -48 38.2 24.4
vertex -47.9 4.7 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 129.3 26.1
vertex -47.9 3.7 42
vertex -48 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 38.2 24.4
vertex -47.9 3.7 42
vertex -48 39.6 26.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 42
vertex 48 131.8 24.1
vertex 48 166 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 42
vertex 48 130.7 26.2
vertex 48 131.8 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 42
vertex 48 129.3 26.1
vertex 48 130.7 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.4 25.2
vertex 48 41.7 24.5
vertex 48 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.6 25.2
vertex 48 128.4 25.2
vertex 48 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.2 25.7
vertex 48 128.8 25.7
vertex 48 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 6 42
vertex 48 129.3 26.1
vertex 48 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.4 25.2
vertex 48 41.6 25.2
vertex 48 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.8 25.7
vertex 48 41.2 25.7
vertex 48 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 129.3 26.1
vertex 48 40.3 26.2
vertex 48 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 129.3 26.1
vertex 48 6 42
vertex 48 40.3 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 40.3 26.2
vertex 48 6 42
vertex 48 38.5 25.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 130.4 22.8
vertex 48 166 0
vertex 48 131.8 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 129.3 22.9
vertex 48 166 0
vertex 48 130.4 22.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.7 24.5
vertex 48 128.4 23.8
vertex 48 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.6 23.8
vertex 48 128.4 23.8
vertex 48 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.4 23.8
vertex 48 41.6 23.8
vertex 48 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.2 23.3
vertex 48 128.8 23.3
vertex 48 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.8 23.3
vertex 48 41.2 23.3
vertex 48 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 39.3 22.7
vertex 48 129.3 22.9
vertex 48 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 6 0
vertex 48 129.3 22.9
vertex 48 39.3 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 6 0
vertex 48 38.5 25.5
vertex 48 6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 38.5 25.5
vertex 48 6 0
vertex 48 39.3 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 129.3 22.9
vertex 48 6 0
vertex 48 166 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.3 0.8 0
vertex -44.3 0.5 42
vertex -47.9 3.7 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.3 0.8 0
vertex -47.9 3.7 42
vertex -47.9 4.7 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 172 0
vertex -46.5 170.5 42
vertex -42 172 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -46.5 170.5 42
vertex -42 172 0
vertex -46.4 170.4 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46 166 42
vertex 48 166 42
vertex 46.4 170.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 42
vertex 46 166 42
vertex 48 6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.8 4.8 42
vertex 48 6 42
vertex 46 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 6 42
vertex 45.8 4.8 42
vertex 46.5 1.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46.4 170.4 42
vertex 45 169 42
vertex 46 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 42
vertex 45 169 42
vertex 46.4 170.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 42
vertex 42 170 42
vertex 45 169 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 172 42
vertex 42 170 42
vertex 42 172 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 172 42
vertex -43.8 169.7 42
vertex 42 170 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -46.5 170.5 42
vertex -43.8 169.7 42
vertex -42 172 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.8 169.7 42
vertex -46.5 170.5 42
vertex -45.8 167.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.8 2.3 42
vertex 46.5 1.5 42
vertex 45.8 4.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.8 2.3 42
vertex 42 0 42
vertex 46.5 1.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2 42
vertex 42 0 42
vertex 43.8 2.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2 42
vertex -42 0 42
vertex 42 0 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45 3 42
vertex -42 0 42
vertex -42 2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45 3 42
vertex -44.3 0.5 42
vertex -42 0 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45 3 42
vertex -47.9 3.7 42
vertex -44.3 0.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -47.9 3.7 42
vertex -45 3 42
vertex -46 6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 167.2 42
vertex -48 166 42
vertex -46 6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 167.2 42
vertex -46.5 170.5 42
vertex -48 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -47.9 3.7 42
vertex -46 6 42
vertex -48 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 29.8 42
vertex -2.6 32.1 42
vertex -3.8 33.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 33.4 42
vertex -3.8 29.8 42
vertex -3.8 33.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 33.4 42
vertex -30.2 29.8 42
vertex -3.8 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 33.4 42
vertex 30.2 29.8 42
vertex 30.2 33.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 33.4 42
vertex 3.8 29.8 42
vertex 30.2 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 33.4 42
vertex 2.6 31.1 42
vertex 3.8 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 159 42
vertex 30.2 47.8 42
vertex 35.9 12.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 33.4 42
vertex 35.9 12.3 42
vertex 30.2 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 29.8 42
vertex 35.9 12.3 42
vertex 30.2 33.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 159 42
vertex 35.6 159.9 42
vertex 29.4 141 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.2 15.4 42
vertex 35.9 12.3 42
vertex 30.2 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 159 42
vertex 29.4 54.5 42
vertex 30.2 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 159 42
vertex 29.4 141 42
vertex 29.4 54.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.6 159.9 42
vertex -29.4 141 42
vertex 29.4 141 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 159 42
vertex -29.4 54.5 42
vertex -29.4 141 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.1 47.8 42
vertex -29.4 54.5 42
vertex -36 159 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 42
vertex -30.2 33.4 42
vertex -30.1 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 33.4 42
vertex -35.8 12.2 42
vertex -30.2 29.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 159 42
vertex -29.4 141 42
vertex -35.7 159.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.7 159.9 42
vertex -29.4 141 42
vertex 35.6 159.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 12 42
vertex 35.9 12.3 42
vertex 30.2 15.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.6 15.2 42
vertex 35 12 42
vertex 30.2 15.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.5 28.9 42
vertex 3.8 29.8 42
vertex 2.6 31.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 29.8 42
vertex -0.5 28.9 42
vertex 3.6 16.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 15.9 42
vertex 3.6 16.2 42
vertex -0.5 28.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 29.8 42
vertex -0.5 28.9 42
vertex -2.6 32.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.5 28.9 42
vertex -3.8 29.8 42
vertex -3.7 15.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 16.2 42
vertex -3.7 15.9 42
vertex 3.7 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 15.8 42
vertex 3.7 15.8 42
vertex -3.7 15.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.7 15.8 42
vertex -3.7 15.8 42
vertex 3.9 15.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 15.5 42
vertex 3.9 15.5 42
vertex -3.7 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 15.5 42
vertex -3.9 15.5 42
vertex 4.2 15.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 15.3 42
vertex 4.2 15.3 42
vertex -3.9 15.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 15.3 42
vertex -4.2 15.3 42
vertex 4.6 15.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.3 15.3 42
vertex 4.6 15.2 42
vertex -4.2 15.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.6 15.2 42
vertex -4.3 15.3 42
vertex 35 12 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 42
vertex -4.3 15.3 42
vertex -30.2 15.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.3 15.3 42
vertex -35.8 12.2 42
vertex 35 12 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 42
vertex -30.1 47.8 42
vertex -36 159 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.2 29.8 42
vertex -35.8 12.2 42
vertex -30.2 15.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.4 54.5 42
vertex 3.9 47.8 42
vertex 30.2 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 47.8 42
vertex 3.9 47.8 42
vertex 29.4 54.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 34.3 42
vertex 3.8 33.4 42
vertex 3.9 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.8 33.4 42
vertex 0.5 34.3 42
vertex 2.6 31.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 47.8 42
vertex -3.8 47.8 42
vertex 0.5 34.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 33.5 42
vertex 0.5 34.3 42
vertex -3.8 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 34.3 42
vertex -3.8 33.5 42
vertex -2.6 32.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.4 54.5 42
vertex -3.8 47.8 42
vertex 29.4 54.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.8 47.8 42
vertex -29.4 54.5 42
vertex -30.1 47.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46.5 170.5 0
vertex 42 172 42
vertex 46.4 170.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 42
vertex 46.5 170.5 0
vertex 42 172 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46.5 1.5 42
vertex 48 6 0
vertex 48 6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 6 0
vertex 46.5 1.5 42
vertex 46.4 1.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 2.5 33.8
vertex -42 2.5 19
vertex -43.9 3.1 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 3
vertex -43.9 3 6
vertex -42 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.9 3 6
vertex -42 2.5 3
vertex -43.3 2.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 2.5 33.8
vertex -43.9 3.1 19
vertex -44.5 3.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 3.5 3
vertex -43.9 3.1 19
vertex -43.9 3 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.9 3.1 19
vertex -44.5 3.5 3
vertex -44.5 3.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 3.5 3
vertex -43.9 3 6
vertex -43.3 2.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 3.5 33.8
vertex -45.2 4.7 3
vertex -45.2 4.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 4.7 3
vertex -44.5 3.5 33.8
vertex -44.5 3.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 4.7 33.8
vertex -45.5 6 3
vertex -45.5 6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 3
vertex -45.2 4.7 33.8
vertex -45.2 4.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 33.8
vertex -45.5 130.3 26.2
vertex -45.5 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 33.8
vertex -45.5 130.3 26.2
vertex -45.5 166 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.4 25.2
vertex -45.5 41.7 24.5
vertex -45.5 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.6 25.2
vertex -45.5 128.4 25.2
vertex -45.5 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.2 25.7
vertex -45.5 128.8 25.7
vertex -45.5 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 40 26.2
vertex -45.5 130.3 26.2
vertex -45.5 6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.4 25.2
vertex -45.5 41.6 25.2
vertex -45.5 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.8 25.7
vertex -45.5 41.2 25.7
vertex -45.5 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 129.3 26.1
vertex -45.5 40.7 26.1
vertex -45.5 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 129.3 26.1
vertex -45.5 40 26.2
vertex -45.5 40.7 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 40 26.2
vertex -45.5 6 33.8
vertex -45.5 38.5 25.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 130.3 26.2
vertex -45.5 40 26.2
vertex -45.5 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 33.8
vertex -45.5 131.8 24.9
vertex -45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 130.7 22.9
vertex -45.5 166 3
vertex -45.5 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 129.3 22.9
vertex -45.5 166 3
vertex -45.5 130.7 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.7 24.5
vertex -45.5 128.4 23.8
vertex -45.5 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.6 23.8
vertex -45.5 128.4 23.8
vertex -45.5 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.4 23.8
vertex -45.5 41.6 23.8
vertex -45.5 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.2 23.3
vertex -45.5 128.8 23.3
vertex -45.5 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.8 23.3
vertex -45.5 41.2 23.3
vertex -45.5 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 39.3 22.7
vertex -45.5 129.3 22.9
vertex -45.5 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 3
vertex -45.5 129.3 22.9
vertex -45.5 39.3 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 33.8
vertex -45.5 39.3 22.7
vertex -45.5 38.5 25.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 3
vertex -45.5 39.3 22.7
vertex -45.5 6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 129.3 22.9
vertex -45.5 6 3
vertex -45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 33.8
vertex -45.2 167.3 3
vertex -45.2 167.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 167.3 3
vertex -45.5 166 33.8
vertex -45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 167.3 33.8
vertex -44.5 168.5 3
vertex -44.5 168.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 168.5 3
vertex -45.2 167.3 33.8
vertex -45.2 167.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 168.5 3
vertex -43.3 169.2 33.8
vertex -44.5 168.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 169.2 33.8
vertex -44.5 168.5 3
vertex -43.3 169.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 169.2 3
vertex -42 169.5 33.8
vertex -43.3 169.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 33.8
vertex -43.3 169.2 3
vertex -42 169.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.5 169.5 18.1
vertex 42 169.5 33.8
vertex 12.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 169.5 14.5
vertex 30.5 169.5 18.1
vertex 12.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 169.5 14.5
vertex 26.7 169.5 13
vertex 30.5 169.5 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 169.5 7.3
vertex 26.7 169.5 13
vertex 17 169.5 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 169.5 7.3
vertex 27.8 169.5 8.5
vertex 26.7 169.5 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 169.5 7.3
vertex 32.7 169.5 5.5
vertex 27.8 169.5 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 8.5 169.5 6
vertex 32.7 169.5 5.5
vertex 15.7 169.5 7.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -7.5 169.5 17.2
vertex 12.5 169.5 18.2
vertex -13.5 169.5 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -7.5 169.5 17.2
vertex 7.4 169.5 17.3
vertex 12.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 169.5 12.3
vertex 7.4 169.5 17.3
vertex -7.5 169.5 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 169.5 12.3
vertex 4.5 169.5 11.7
vertex 7.4 169.5 17.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.5 169.5 5.9
vertex 4.5 169.5 11.7
vertex -4.5 169.5 12.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.5 169.5 5.9
vertex 8.5 169.5 6
vertex 4.5 169.5 11.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -13.5 169.5 18.1
vertex -42 169.5 33.8
vertex -31.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -27 169.5 14.5
vertex -13.5 169.5 18.1
vertex -31.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -27 169.5 14.5
vertex -17.3 169.5 13
vertex -13.5 169.5 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 169.5 7.3
vertex -17.3 169.5 13
vertex -27 169.5 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 169.5 7.3
vertex -16.2 169.5 8.5
vertex -17.3 169.5 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 169.5 7.3
vertex -13.4 169.5 6.2
vertex -16.2 169.5 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33 169.5 5.8
vertex -13.4 169.5 6.2
vertex -28.3 169.5 7.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -13.4 169.5 6.2
vertex -33 169.5 5.8
vertex -8.5 169.5 5.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 33.8
vertex -36.6 169.5 17.3
vertex -31.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 33.8
vertex -39.3 169.5 13
vertex -36.6 169.5 17.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 3
vertex -8.5 169.5 5.9
vertex -33 169.5 5.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.5 169.5 5.9
vertex -42 169.5 3
vertex 8.5 169.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 169.5 3
vertex 8.5 169.5 6
vertex -42 169.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 169.5 7.4
vertex -42 169.5 3
vertex -33 169.5 5.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.3 169.5 13
vertex -42 169.5 3
vertex -37.6 169.5 7.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 3
vertex -39.3 169.5 13
vertex -42 169.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 33.8
vertex -13.5 169.5 18.1
vertex 42 169.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 12.5 169.5 18.2
vertex 42 169.5 33.8
vertex -13.5 169.5 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.5 169.5 17.2
vertex 42 169.5 33.8
vertex 30.5 169.5 18.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.2 169.5 13.5
vertex 42 169.5 33.8
vertex 36.5 169.5 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.2 169.5 13.5
vertex 42 169.5 3
vertex 42 169.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 169.5 8.4
vertex 42 169.5 3
vertex 39.2 169.5 13.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.7 169.5 5.5
vertex 42 169.5 3
vertex 38.3 169.5 8.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 8.5 169.5 6
vertex 42 169.5 3
vertex 32.7 169.5 5.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 169.5 3
vertex 43.3 169.2 33.8
vertex 42 169.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 169.2 33.8
vertex 42 169.5 3
vertex 43.3 169.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 169.2 3
vertex 44.5 168.5 33.8
vertex 43.3 169.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 168.5 33.8
vertex 43.3 169.2 3
vertex 44.5 168.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 167.3 3
vertex 44.5 168.5 33.8
vertex 44.5 168.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 168.5 33.8
vertex 45.2 167.3 3
vertex 45.2 167.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 166 3
vertex 45.2 167.3 33.8
vertex 45.2 167.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 167.3 33.8
vertex 45.5 166 3
vertex 45.5 166 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 131.8 24.9
vertex 45.5 166 33.8
vertex 45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 166 3
vertex 45.5 130.7 22.8
vertex 45.5 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 166 3
vertex 45.5 129.3 22.9
vertex 45.5 130.7 22.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.4 23.8
vertex 45.5 41.7 24.5
vertex 45.5 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.6 23.8
vertex 45.5 128.4 23.8
vertex 45.5 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.2 23.3
vertex 45.5 128.8 23.3
vertex 45.5 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 3
vertex 45.5 129.3 22.9
vertex 45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.4 23.8
vertex 45.5 41.6 23.8
vertex 45.5 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.8 23.3
vertex 45.5 41.2 23.3
vertex 45.5 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 129.3 22.9
vertex 45.5 39.9 22.7
vertex 45.5 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 129.3 22.9
vertex 45.5 6 3
vertex 45.5 39.9 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 45.5 38.2 24.1
vertex 45.5 6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 39.9 22.7
vertex 45.5 6 3
vertex 45.5 38.2 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 130.4 26.2
vertex 45.5 166 33.8
vertex 45.5 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 40 26.2
vertex 45.5 130.4 26.2
vertex 45.5 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.7 24.5
vertex 45.5 128.4 25.2
vertex 45.5 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.6 25.2
vertex 45.5 128.4 25.2
vertex 45.5 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.4 25.2
vertex 45.5 41.6 25.2
vertex 45.5 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.2 25.7
vertex 45.5 128.8 25.7
vertex 45.5 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.8 25.7
vertex 45.5 41.2 25.7
vertex 45.5 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 40.7 26.1
vertex 45.5 129.3 26.1
vertex 45.5 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 40 26.2
vertex 45.5 129.3 26.1
vertex 45.5 40.7 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 130.4 26.2
vertex 45.5 40 26.2
vertex 45.5 6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 130.4 26.2
vertex 45.5 6 33.8
vertex 45.5 166 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 39 25.9
vertex 45.5 6 33.8
vertex 45.5 40 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 38.2 24.1
vertex 45.5 6 33.8
vertex 45.5 39 25.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 4.7 3
vertex 45.5 6 33.8
vertex 45.5 6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 45.2 4.7 3
vertex 45.2 4.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 3.5 3
vertex 45.2 4.7 33.8
vertex 45.2 4.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 4.7 33.8
vertex 44.5 3.5 3
vertex 44.5 3.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 3.5 3
vertex 43.3 2.8 33.8
vertex 44.5 3.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 2.8 33.8
vertex 44.5 3.5 3
vertex 43.3 2.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 2.8 3
vertex 42 2.5 33.8
vertex 43.3 2.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 33.8
vertex 43.3 2.8 3
vertex 42 2.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 2.5 6
vertex -38 2.5 19
vertex -36 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 2.5 19
vertex -36 2.5 6
vertex -38 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 2.5 6
vertex -34 2.5 19
vertex -32 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 2.5 19
vertex -32 2.5 6
vertex -34 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 2.5 19
vertex -17.3 2.5 13.2
vertex -30 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 2.5 6
vertex -17.3 2.5 13.2
vertex 1 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 2.5 13.2
vertex 1 2.5 6
vertex -17.3 2.5 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 2.5 6
vertex -17.3 2.5 9.2
vertex 1 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 2.5 6
vertex 3 2.5 19
vertex 5 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 2.5 19
vertex 5 2.5 6
vertex 3 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 2.5 6
vertex 7 2.5 19
vertex 9 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 2.5 19
vertex 9 2.5 6
vertex 7 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 2.5 6
vertex 11 2.5 19
vertex 13 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 2.5 19
vertex 13 2.5 6
vertex 11 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 2.5 6
vertex 15 2.5 19
vertex 17 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 2.5 19
vertex 17 2.5 6
vertex 15 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 2.5 6
vertex 19 2.5 19
vertex 21 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 2.5 19
vertex 21 2.5 6
vertex 19 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 2.5 6
vertex 23 2.5 19
vertex 25 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 2.5 19
vertex 25 2.5 6
vertex 23 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 2.5 6
vertex 27 2.5 19
vertex 29 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 2.5 19
vertex 29 2.5 6
vertex 27 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 2.5 6
vertex 31 2.5 19
vertex 33 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 2.5 19
vertex 33 2.5 6
vertex 31 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 2.5 6
vertex 35 2.5 19
vertex 37 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 2.5 19
vertex 37 2.5 6
vertex 35 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 2.5 19
vertex 42 2.5 33.8
vertex 39 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 3
vertex 39 2.5 19
vertex 42 2.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 3
vertex 37 2.5 6
vertex 39 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 2.5 6
vertex 42 2.5 3
vertex 35 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 2.5 6
vertex 42 2.5 3
vertex 33 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 2.5 6
vertex 42 2.5 3
vertex 31 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 2.5 6
vertex 42 2.5 3
vertex 29 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 2.5 6
vertex 42 2.5 3
vertex 27 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 2.5 6
vertex 42 2.5 3
vertex 25 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 2.5 6
vertex 42 2.5 3
vertex 23 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 2.5 6
vertex 42 2.5 3
vertex 21 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 2.5 6
vertex 42 2.5 3
vertex 19 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 2.5 6
vertex 42 2.5 3
vertex 17 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 2.5 6
vertex 42 2.5 3
vertex 15 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 2.5 6
vertex 42 2.5 3
vertex 13 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 2.5 6
vertex 42 2.5 3
vertex 11 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 2.5 6
vertex 42 2.5 3
vertex 9 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 2.5 6
vertex 42 2.5 3
vertex 7 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 2.5 6
vertex 42 2.5 3
vertex 5 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 2.5 6
vertex 42 2.5 3
vertex 3 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 2.5 6
vertex 42 2.5 3
vertex 1 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 3
vertex 1 2.5 6
vertex 42 2.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 2.5 6
vertex -42 2.5 3
vertex -30 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 2.5 6
vertex -42 2.5 3
vertex -32 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 2.5 6
vertex -42 2.5 3
vertex -34 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 2.5 6
vertex -42 2.5 3
vertex -36 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 2.5 6
vertex -42 2.5 3
vertex -40 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 2.5 19
vertex 42 2.5 3
vertex 39 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 2.5 6
vertex -42 2.5 3
vertex -38 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 2.5 6
vertex -42 2.5 3
vertex -42 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 2.5 19
vertex 42 2.5 33.8
vertex 37 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 2.5 19
vertex 42 2.5 33.8
vertex 35 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 2.5 19
vertex 42 2.5 33.8
vertex 33 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 2.5 19
vertex 42 2.5 33.8
vertex 31 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 2.5 19
vertex 42 2.5 33.8
vertex 29 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 2.5 19
vertex 42 2.5 33.8
vertex 27 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 2.5 19
vertex 42 2.5 33.8
vertex 25 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 2.5 19
vertex 42 2.5 33.8
vertex 23 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 2.5 19
vertex 42 2.5 33.8
vertex 21 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 2.5 19
vertex 42 2.5 33.8
vertex 19 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 2.5 19
vertex 42 2.5 33.8
vertex 17 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 2.5 19
vertex 42 2.5 33.8
vertex 15 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 2.5 19
vertex 42 2.5 33.8
vertex 13 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 2.5 19
vertex 42 2.5 33.8
vertex 11 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 2.5 19
vertex 42 2.5 33.8
vertex 9 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 2.5 19
vertex 42 2.5 33.8
vertex 7 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 2.5 19
vertex 42 2.5 33.8
vertex 5 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 2.5 19
vertex 42 2.5 33.8
vertex 3 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 33.8
vertex 1 2.5 19
vertex -42.9 2.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 2.5 19
vertex -42.9 2.5 33.8
vertex 1 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 2.5 19
vertex -42.9 2.5 33.8
vertex -30 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 2.5 19
vertex -42.9 2.5 33.8
vertex -32 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 2.5 19
vertex -42.9 2.5 33.8
vertex -34 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 2.5 19
vertex -42.9 2.5 33.8
vertex -36 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 2.5 19
vertex -42.9 2.5 33.8
vertex -38 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 2.5 19
vertex -42 2.5 19
vertex -42.9 2.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 2.5 6
vertex -42 2.5 19
vertex -40 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 19
vertex -40 2.5 6
vertex -42 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 2.5 13.2
vertex -30 2.5 19
vertex -17.3 2.5 13.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 2.5 6
vertex -26.7 2.5 13.2
vertex -26.7 2.5 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 2.5 13.2
vertex -30 2.5 6
vertex -30 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 2.5 9.2
vertex -30 2.5 6
vertex -26.7 2.5 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 168.5 27
vertex 43.2 165.8 27
vertex 45.2 6.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 6.2 27
vertex 45.2 6.2 27
vertex 43.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 6.2 27
vertex 43.2 6.2 27
vertex 44.4 3.6 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 168.5 27
vertex 42.9 166.9 27
vertex 43.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 168.5 27
vertex 41.8 167.2 27
vertex 42.9 166.9 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 169.2 27
vertex 41.8 167.2 27
vertex 44.5 168.5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 169.2 27
vertex -42.7 167 27
vertex 41.8 167.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.4 168.4 27
vertex -42.7 167 27
vertex -41.8 169.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.7 167 27
vertex -44.4 168.4 27
vertex -43.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.7 5 27
vertex 44.4 3.6 27
vertex 43.2 6.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.7 5 27
vertex 41.8 2.8 27
vertex 44.4 3.6 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 4.8 27
vertex 41.8 2.8 27
vertex 42.7 5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 4.8 27
vertex -44.5 3.5 27
vertex 41.8 2.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 5.1 27
vertex -44.5 3.5 27
vertex -41.8 4.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 3.5 27
vertex -42.9 5.1 27
vertex -43.2 6.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 27
vertex -45.2 165.8 27
vertex -43.2 6.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 27
vertex -44.4 168.4 27
vertex -45.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 3.5 27
vertex -43.2 6.2 27
vertex -45.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 45 22
vertex 43.3 125 22
vertex 43.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 6.2 22
vertex 45.2 6.2 22
vertex 44 3.3 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 6.2 22
vertex 43.3 45 22
vertex 45.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 125 22
vertex 45.2 165.8 22
vertex 43.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 6.2 22
vertex 43.3 35 22
vertex 43.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 6.2 22
vertex 43.2 6.2 22
vertex 43.3 35 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 3.3 22
vertex 42.9 5.1 22
vertex 43.2 6.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 3.3 22
vertex 41.8 4.8 22
vertex 42.9 5.1 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 2.8 22
vertex 41.8 4.8 22
vertex 44 3.3 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 2.8 22
vertex -42.9 5.1 22
vertex 41.8 4.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.4 3.6 22
vertex -42.9 5.1 22
vertex -41.8 2.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 6.2 22
vertex -43.3 45 22
vertex -43.3 35 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 45 22
vertex -45.2 6.2 22
vertex -43.3 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 5.1 22
vertex -45.2 6.2 22
vertex -43.3 35 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 135 22
vertex 45.2 165.8 22
vertex 43.3 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.9 166.9 22
vertex 45.2 165.8 22
vertex 43.3 135 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 165.8 22
vertex 42.9 166.9 22
vertex 44.4 168.4 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.9 166.9 22
vertex 41.8 169.2 22
vertex 44.4 168.4 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 167.2 22
vertex 41.8 169.2 22
vertex 42.9 166.9 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 167.2 22
vertex -44 168.7 22
vertex 41.8 169.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 166.9 22
vertex -44 168.7 22
vertex -41.8 167.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 168.7 22
vertex -42.9 166.9 22
vertex -43.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 165.8 22
vertex -43.3 125 22
vertex -45.2 6.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 125 22
vertex -45.2 165.8 22
vertex -43.3 135 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 5.1 22
vertex -44.4 3.6 22
vertex -45.2 6.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 135 22
vertex -45.2 165.8 22
vertex -43.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 168.7 22
vertex -43.2 165.8 22
vertex -45.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 125 22
vertex -43.3 45 22
vertex -43.3 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.4 3.6 27
vertex 45.2 6.2 22
vertex 45.2 6.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 6.2 22
vertex 44.4 3.6 27
vertex 44 3.3 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 6.2 27
vertex 45.2 165.8 22
vertex 44.5 168.5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 165.8 22
vertex 45.2 6.2 27
vertex 45.2 6.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.4 168.4 22
vertex 44.5 168.5 27
vertex 45.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 168.5 27
vertex 44.4 168.4 22
vertex 41.8 169.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 169.2 22
vertex -41.8 169.2 27
vertex 44.5 168.5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 169.2 27
vertex 41.8 169.2 22
vertex -44 168.7 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 168.7 22
vertex -44.4 168.4 27
vertex -41.8 169.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 165.8 22
vertex -44.4 168.4 27
vertex -44 168.7 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.4 168.4 27
vertex -45.2 165.8 22
vertex -45.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 6.2 22
vertex -45.2 165.8 27
vertex -45.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 165.8 27
vertex -45.2 6.2 22
vertex -44.5 3.5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.4 3.6 22
vertex -44.5 3.5 27
vertex -45.2 6.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 3.5 27
vertex -44.4 3.6 22
vertex -41.8 2.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 2.8 22
vertex 41.8 2.8 27
vertex -44.5 3.5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 2.8 27
vertex -41.8 2.8 22
vertex 44 3.3 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 3.3 22
vertex 44.4 3.6 27
vertex 41.8 2.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 5.1 22
vertex -42.9 5.1 27
vertex -41.8 4.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 5.1 27
vertex -42.9 5.1 22
vertex -43.2 6.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 27
vertex -43.2 135 27
vertex -43.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 27
vertex -43.2 125 27
vertex -43.2 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 125 27
vertex -43.2 45 27
vertex -43.2 125 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 27
vertex -43.2 45 27
vertex -43.2 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 27
vertex -43.2 35 27
vertex -43.2 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 6.2 27
vertex -43.2 35 27
vertex -43.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 6.2 27
vertex -43.3 35 22
vertex -43.2 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 35 22
vertex -43.2 6.2 27
vertex -42.9 5.1 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 22
vertex -43.2 135 27
vertex -43.3 135 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 125 22
vertex -43.2 45 27
vertex -43.3 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 165.8 27
vertex -42.9 166.9 22
vertex -42.7 167 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 166.9 22
vertex -43.2 165.8 27
vertex -43.2 165.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.7 167 27
vertex -42.9 166.9 22
vertex -41.8 167.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 167.2 22
vertex 41.8 167.2 27
vertex -42.7 167 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 167.2 27
vertex -41.8 167.2 22
vertex 42.9 166.9 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.9 166.9 22
vertex 42.9 166.9 27
vertex 41.8 167.2 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.9 166.9 27
vertex 42.9 166.9 22
vertex 43.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 35 22
vertex 43.2 6.2 22
vertex 43.2 35 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 125 22
vertex 43.2 45 22
vertex 43.2 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 135 22
vertex 43.2 165.8 27
vertex 42.9 166.9 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 135 27
vertex 43.2 165.8 27
vertex 43.3 135 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 125 27
vertex 43.2 165.8 27
vertex 43.2 135 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 45 27
vertex 43.2 125 27
vertex 43.2 45 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 45 27
vertex 43.2 165.8 27
vertex 43.2 125 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 35 27
vertex 43.2 165.8 27
vertex 43.2 45 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 35 27
vertex 43.2 6.2 27
vertex 43.2 165.8 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 6.2 27
vertex 43.2 35 27
vertex 43.2 6.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.9 5.1 22
vertex 43.2 6.2 27
vertex 43.2 6.2 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 6.2 27
vertex 42.9 5.1 22
vertex 42.7 5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.7 5 27
vertex 42.9 5.1 22
vertex 41.8 4.8 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 4.8 22
vertex -41.8 4.8 27
vertex 42.7 5 27
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 4.8 27
vertex 41.8 4.8 22
vertex -42.9 5.1 22
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 64.7 33.8
vertex -37.8 143.5 33.8
vertex -37.8 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 64.7 33.8
vertex -38 142.3 33.8
vertex -37.8 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.7 65.8 33.8
vertex -38 142.3 33.8
vertex -38 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.7 65.8 33.8
vertex -38.7 141.2 33.8
vertex -38 142.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 66.5 33.8
vertex -38.7 141.2 33.8
vertex -38.7 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 66.5 33.8
vertex -39.8 140.5 33.8
vertex -38.7 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41 66.8 33.8
vertex -39.8 140.5 33.8
vertex -39.8 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41 66.8 33.8
vertex -41 140.2 33.8
vertex -39.8 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.2 66.5 33.8
vertex -41 140.2 33.8
vertex -41 66.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.2 66.5 33.8
vertex -42.2 140.5 33.8
vertex -41 140.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 65.8 33.8
vertex -42.2 140.5 33.8
vertex -42.2 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 65.8 33.8
vertex -43.3 141.2 33.8
vertex -42.2 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 64.7 33.8
vertex -43.3 141.2 33.8
vertex -43.3 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 64.7 33.8
vertex -44 142.3 33.8
vertex -43.3 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.2 63.5 33.8
vertex -44 142.3 33.8
vertex -44 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 142.3 33.8
vertex -44.2 63.5 33.8
vertex -44.3 144 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.3 44.5 33.8
vertex 45.5 6 33.8
vertex 37.7 17 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 37.3 44.5 33.8
vertex 37.4 46.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.6 19.7 33.8
vertex 37.3 44.5 33.8
vertex 37.7 17 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.6 19.7 33.8
vertex 36.6 43.5 33.8
vertex 37.3 44.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.6 20.4 33.8
vertex 36.6 43.5 33.8
vertex 36.6 19.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.6 20.4 33.8
vertex 35.6 42.8 33.8
vertex 36.6 43.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 20.6 33.8
vertex 35.6 42.8 33.8
vertex 35.6 20.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 20.6 33.8
vertex 34.5 42.6 33.8
vertex 35.6 42.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 20.6 33.8
vertex 34.5 42.6 33.8
vertex 34.5 20.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 42.6 33.8
vertex 34.4 20.6 33.8
vertex 34.4 42.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 64.7 33.8
vertex 44.2 143.5 33.8
vertex 44.2 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44 64.7 33.8
vertex 44 142.3 33.8
vertex 44.2 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 65.8 33.8
vertex 44 142.3 33.8
vertex 44 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.3 65.8 33.8
vertex 43.3 141.2 33.8
vertex 44 142.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 66.5 33.8
vertex 43.3 141.2 33.8
vertex 43.3 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 66.5 33.8
vertex 42.2 140.5 33.8
vertex 43.3 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41 66.8 33.8
vertex 42.2 140.5 33.8
vertex 42.2 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41 66.8 33.8
vertex 41 140.2 33.8
vertex 42.2 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.8 66.5 33.8
vertex 41 140.2 33.8
vertex 41 66.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.8 66.5 33.8
vertex 39.8 140.5 33.8
vertex 41 140.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.7 65.8 33.8
vertex 39.8 140.5 33.8
vertex 39.8 66.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.7 65.8 33.8
vertex 38.7 141.2 33.8
vertex 39.8 140.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38 64.7 33.8
vertex 38.7 141.2 33.8
vertex 38.7 65.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38 64.7 33.8
vertex 38 142.3 33.8
vertex 38.7 141.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 63.5 33.8
vertex 38 142.3 33.8
vertex 38 64.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38 142.3 33.8
vertex 37.8 63.5 33.8
vertex 37.8 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 33.8
vertex 45.5 6 33.8
vertex 45.2 4.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 44.2 63.5 33.8
vertex 45.5 166 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 33.8
vertex 45.2 4.7 33.8
vertex 44.5 3.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.2 143.5 33.8
vertex 45.5 166 33.8
vertex 44.2 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.7 145.3 33.8
vertex 45.5 166 33.8
vertex 44.2 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 43.4 61.1 33.8
vertex 44.2 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 33.8
vertex 44.5 3.5 33.8
vertex 43.3 2.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 37.4 46.8 33.8
vertex 43.4 61.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 42 2.5 33.8
vertex 34.6 14.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.4 61.1 33.8
vertex 37.4 46.8 33.8
vertex 39.1 60.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.2 48.6 33.8
vertex 39.1 60.6 33.8
vertex 37.4 46.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 33.8
vertex 34.6 14.3 33.8
vertex 37.7 17 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 33.8
vertex 31.4 13.6 33.8
vertex 34.6 14.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 33.8
vertex 3.5 13.6 33.8
vertex 31.4 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 13.6 33.8
vertex 3.5 13.6 33.8
vertex 42 2.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 2.5 33.8
vertex -3.5 13.6 33.8
vertex 42 2.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 13.6 33.8
vertex -42.9 2.5 33.8
vertex -30.5 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 45.6 33.8
vertex -38.2 61.7 33.8
vertex -37.8 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 17.4 33.8
vertex -39.6 19.9 33.8
vertex -38.8 22.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 33.8
vertex -37.6 17.4 33.8
vertex -34.7 14.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 17.4 33.8
vertex -42.6 20.4 33.8
vertex -39.6 19.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.5 13.6 33.8
vertex -42.9 2.5 33.8
vertex -34.1 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 2.5 33.8
vertex -34.7 14.4 33.8
vertex -34.1 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 33.8
vertex -34.7 14.4 33.8
vertex -42.9 2.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 17.4 33.8
vertex -45.5 6 33.8
vertex -42.6 20.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.6 20.4 33.8
vertex -45.5 6 33.8
vertex -43.2 22 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.2 63.5 33.8
vertex -43.2 22 33.8
vertex -45.5 6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 22 33.8
vertex -44 62.3 33.8
vertex -43.3 61.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 22 33.8
vertex -44.2 63.5 33.8
vertex -44 62.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 33.8
vertex -42.9 2.5 33.8
vertex -44.5 3.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.2 146.9 33.8
vertex 45.5 166 33.8
vertex 43.7 145.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 157.9 33.8
vertex 45.5 166 33.8
vertex 41.2 146.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 158.1 33.8
vertex 45.5 166 33.8
vertex 34.4 157.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.3 158.3 33.8
vertex 45.5 166 33.8
vertex 34.4 158.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 169.5 33.8
vertex 45.5 166 33.8
vertex 34.3 158.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 157.9 33.8
vertex 41.2 146.9 33.8
vertex 38.2 145.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 157.9 33.8
vertex 38.2 145.3 33.8
vertex 37.8 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 48.6 33.8
vertex 39.1 60.6 33.8
vertex 35.2 48.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.1 60.6 33.8
vertex 34.4 48.6 33.8
vertex 37.8 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.8 63.5 33.8
vertex 34.4 48.6 33.8
vertex 37.8 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 157.9 33.8
vertex 37.8 143.5 33.8
vertex 34.4 48.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 167.3 33.8
vertex 42 169.5 33.8
vertex 44.5 168.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 168.5 33.8
vertex 42 169.5 33.8
vertex 43.3 169.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 166 33.8
vertex 42 169.5 33.8
vertex 45.2 167.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.1 158.4 33.8
vertex 42 169.5 33.8
vertex 34.3 158.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.9 158.4 33.8
vertex 42 169.5 33.8
vertex 34.1 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 33.8
vertex 42 169.5 33.8
vertex 33.9 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 63.5 33.8
vertex -34.4 48.6 33.8
vertex -36.7 47.8 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 63.5 33.8
vertex -36.7 47.8 33.8
vertex -37.5 45.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 48.6 33.8
vertex -37.8 63.5 33.8
vertex -34.4 157.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.8 143.5 33.8
vertex -34.4 157.9 33.8
vertex -37.8 63.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.1 146.4 33.8
vertex -34.4 157.9 33.8
vertex -37.8 143.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.8 146.3 33.8
vertex -34.4 157.9 33.8
vertex -39.1 146.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 33.8
vertex -42 169.5 33.8
vertex 42 169.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 158.4 33.8
vertex -42 169.5 33.8
vertex -33.9 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.3 158.3 33.8
vertex -42 169.5 33.8
vertex -34.1 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 33.8
vertex -34.3 158.3 33.8
vertex -34.4 158.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 33.8
vertex -34.4 157.9 33.8
vertex -42.8 146.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 157.9 33.8
vertex -45.5 166 33.8
vertex -34.4 158.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.3 158.3 33.8
vertex -45.5 166 33.8
vertex -42 169.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 33.8
vertex -42.8 146.3 33.8
vertex -44.3 144 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 33.8
vertex -45.5 166 33.8
vertex -43.3 169.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 33.8
vertex -44.2 63.5 33.8
vertex -45.5 6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 33.8
vertex -44.5 3.5 33.8
vertex -45.2 4.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.2 63.5 33.8
vertex -45.5 166 33.8
vertex -44.3 144 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 169.2 33.8
vertex -45.5 166 33.8
vertex -44.5 168.5 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 168.5 33.8
vertex -45.5 166 33.8
vertex -45.2 167.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 20.7 33.8
vertex -38.8 22.9 33.8
vertex -34.4 42.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.8 22.9 33.8
vertex -35.2 20.7 33.8
vertex -37.6 17.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 24.3 33.8
vertex -34.4 42.6 33.8
vertex -38.8 22.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 42.6 33.8
vertex -40.9 24.3 33.8
vertex -36.7 43.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 45.6 33.8
vertex -41.2 60.1 33.8
vertex -38.2 61.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 23.3 33.8
vertex -36.7 43.4 33.8
vertex -40.9 24.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.7 43.4 33.8
vertex -42.9 23.3 33.8
vertex -37.5 45.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 45.6 33.8
vertex -42.9 23.3 33.8
vertex -43.3 61.2 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 61.2 33.8
vertex -42.9 23.3 33.8
vertex -43.2 22 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 45.6 33.8
vertex -43.3 61.2 33.8
vertex -41.2 60.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.9 12.3 42
vertex 35.8 159.8 35
vertex 36 159 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.8 159.8 35
vertex 35.9 12.3 42
vertex 35.8 12.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 159 42
vertex 35.8 159.8 35
vertex 35.6 159.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.8 159.8 35
vertex -35.7 159.9 42
vertex 35.6 159.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.7 159.9 42
vertex 35.8 159.8 35
vertex -35.6 159.9 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 159 35
vertex -35.7 159.9 42
vertex -35.6 159.9 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.7 159.9 42
vertex -36 159 35
vertex -36 159 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 35
vertex -36 159 42
vertex -36 159 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 159 42
vertex -35.8 12.2 35
vertex -35.8 12.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 35
vertex 35 12 42
vertex -35.8 12.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 12 42
vertex -35.8 12.2 35
vertex 35.8 12.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.8 12.2 35
vertex 35.9 12.3 42
vertex 35 12 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 13.6 33.8
vertex -34.1 13.6 39
vertex -31.6 13.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 13.6 33.8
vertex -34.5 14.3 39
vertex -34.1 13.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.5 14.3 39
vertex -34.1 13.6 33.8
vertex -34.7 14.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 48.6 39
vertex -34.4 157.9 33.8
vertex -34.4 157.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 157.9 33.8
vertex -34.4 48.6 39
vertex -34.4 48.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 20.6 39
vertex -34.4 42.6 33.8
vertex -34.3 42.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 42.6 33.8
vertex -34.4 20.6 39
vertex -35.2 20.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 157.9 39
vertex -34.4 158.1 33.8
vertex -34.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 158.1 33.8
vertex -34.4 157.9 39
vertex -34.4 157.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 158.1 39
vertex -34.3 158.3 33.8
vertex -34.3 158.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.3 158.3 33.8
vertex -34.4 158.1 39
vertex -34.4 158.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.3 158.3 33.8
vertex -34.1 158.4 39
vertex -34.3 158.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 158.4 39
vertex -34.3 158.3 33.8
vertex -34.1 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 158.4 33.8
vertex -33.9 158.4 39
vertex -34.1 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 39
vertex -34.1 158.4 33.8
vertex -33.9 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 39
vertex -32.3 158.2 36
vertex -32.3 157.8 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 33.8
vertex -31 158.2 36
vertex -32.3 158.2 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31 158.2 36
vertex -33.9 158.4 33.8
vertex -18.9 158.3 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.9 158.3 36
vertex -33.9 158.4 33.8
vertex 18.9 158.4 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.9 158.4 33.8
vertex 18.9 158.4 36
vertex -33.9 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.9 158.4 36
vertex 33.9 158.4 33.8
vertex 31 158.2 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 158.4 33.8
vertex -32.3 158.2 36
vertex -33.9 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.9 158.3 36
vertex 18.9 158.4 39
vertex -18.9 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.9 158.4 39
vertex -18.9 158.3 36
vertex 18.9 158.4 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.3 158.2 36
vertex 33.9 158.4 33.8
vertex 32.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 158.2 36
vertex 33.9 158.4 33.8
vertex 32.3 158.2 36
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.9 158.4 33.8
vertex 34.1 158.4 39
vertex 32.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.1 158.4 39
vertex 33.9 158.4 33.8
vertex 34.1 158.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.1 158.4 33.8
vertex 34.3 158.3 39
vertex 34.1 158.4 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.3 158.3 39
vertex 34.1 158.4 33.8
vertex 34.3 158.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 158.1 33.8
vertex 34.3 158.3 39
vertex 34.3 158.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.3 158.3 39
vertex 34.4 158.1 33.8
vertex 34.4 158.1 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 157.9 33.8
vertex 34.4 158.1 39
vertex 34.4 158.1 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 158.1 39
vertex 34.4 157.9 33.8
vertex 34.4 157.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 48.6 33.8
vertex 34.4 157.9 39
vertex 34.4 157.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 157.9 39
vertex 34.4 48.6 33.8
vertex 34.4 48.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 20.6 33.8
vertex 34.4 42.6 39
vertex 34.4 42.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 42.6 39
vertex 34.4 20.6 33.8
vertex 34.3 20.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 14.3 33.8
vertex 31.1 13.5 39
vertex 34.5 14.2 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.1 13.5 39
vertex 34.6 14.3 33.8
vertex 31.4 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.6 13.8 39
vertex -30.5 13.6 33.8
vertex -34.1 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 13.6 33.8
vertex -2.3 13.9 39
vertex 2.3 13.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 13.9 39
vertex 3.5 13.6 33.8
vertex -3.5 13.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.7 167.8 35
vertex 35.8 159.8 35
vertex 46 6 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.8 12.2 35
vertex 46 6 35
vertex 35.8 159.8 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.7 167.8 35
vertex 43.2 169.8 35
vertex 35.8 159.8 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.7 2.6 35
vertex 46 6 35
vertex 35.8 12.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 169.8 35
vertex -35.6 159.9 35
vertex 35.8 159.8 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.6 21.5 35
vertex -35.8 12.2 35
vertex -36 159 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 159 35
vertex -39.7 23.9 35
vertex -38.6 21.5 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 159 35
vertex -42.3 24 35
vertex -39.7 23.9 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.7 169.4 35
vertex -35.6 159.9 35
vertex 43.2 169.8 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -46 166 35
vertex -35.6 159.9 35
vertex -44.7 169.4 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.6 159.9 35
vertex -46 166 35
vertex -36 159 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 159 35
vertex -46 166 35
vertex -42.3 24 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 35
vertex 44.7 2.6 35
vertex 35.8 12.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.5 19.6 35
vertex -35.8 12.2 35
vertex -38.6 21.5 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.7 4.2 35
vertex -35.8 12.2 35
vertex -41.5 19.6 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 35
vertex -43.2 2.2 35
vertex 44.7 2.6 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.7 4.2 35
vertex -41.5 19.6 35
vertex -43.3 21.6 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.8 12.2 35
vertex -45.7 4.2 35
vertex -43.2 2.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.3 24 35
vertex -46 166 35
vertex -43.3 21.6 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.7 4.2 35
vertex -43.3 21.6 35
vertex -46 166 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 16.5 37.4
vertex -33.9 16.8 31.4
vertex -35.3 17.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 18.4 31.4
vertex -35.4 18 37.4
vertex -35.3 17.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 18.4 31.4
vertex -33.8 18.3 37.4
vertex -35.4 18 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.8 18.3 37.4
vertex -35.1 18.4 31.4
vertex -33.7 18.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 16.8 31.4
vertex -33.8 18.3 37.4
vertex -33.7 18.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.8 18.3 37.4
vertex -33.9 16.8 31.4
vertex -34.4 16.5 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 16.5 37.4
vertex -35.3 17.1 31.4
vertex -35.4 18 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.4 16.5 37.4
vertex -35.4 18 37.4
vertex -33.8 18.3 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 44.8 31.4
vertex -35.3 45 37.4
vertex -33.5 45.2 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 45 37.4
vertex -33.9 44.8 31.4
vertex -35.3 45.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 45 37.4
vertex -35.1 46.4 31.4
vertex -34.9 46.5 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 46.4 31.4
vertex -35.3 45 37.4
vertex -35.3 45.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.7 46.1 31.4
vertex -33.5 45.2 37.4
vertex -34.9 46.5 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.9 46.5 37.4
vertex -35.1 46.4 31.4
vertex -33.7 46.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.9 44.8 31.4
vertex -33.5 45.2 37.4
vertex -33.7 46.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 45 37.4
vertex -34.9 46.5 37.4
vertex -33.5 45.2 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.5 17.4 31.4
vertex 35.2 18.3 37.4
vertex 34.7 18.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 16.5 37.4
vertex 35.5 17.4 31.4
vertex 34.3 16.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.6 18 37.4
vertex 33.5 17.8 31.4
vertex 34.7 18.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.2 18.3 37.4
vertex 35.5 17.4 31.4
vertex 34.6 16.5 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.7 18.5 31.4
vertex 35.2 18.3 37.4
vertex 33.6 18 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 16.5 37.4
vertex 33.5 17.8 31.4
vertex 33.6 18 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.5 17.8 31.4
vertex 34.6 16.5 37.4
vertex 34.3 16.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 16.5 37.4
vertex 33.6 18 37.4
vertex 35.2 18.3 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.5 45.4 31.4
vertex 35.2 46.3 37.4
vertex 34.7 46.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 44.5 37.4
vertex 35.5 45.4 31.4
vertex 34.3 44.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.6 46 37.4
vertex 33.5 45.8 31.4
vertex 34.7 46.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.2 46.3 37.4
vertex 35.5 45.4 31.4
vertex 34.6 44.5 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.7 46.5 31.4
vertex 35.2 46.3 37.4
vertex 33.6 46 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 44.5 37.4
vertex 33.5 45.8 31.4
vertex 33.6 46 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.5 45.8 31.4
vertex 34.6 44.5 37.4
vertex 34.3 44.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.6 44.5 37.4
vertex 33.6 46 37.4
vertex 35.2 46.3 37.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 144.7 29.8
vertex -39.8 143.6 33.8
vertex -41.9 144.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 143.6 33.8
vertex -41.2 144.7 29.8
vertex -39.8 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 142.3 33.8
vertex -41.9 144.4 33.8
vertex -39.8 143.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 142.3 33.8
vertex -42.1 143.4 29.8
vertex -41.9 144.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.1 143.4 29.8
vertex -41.2 142.3 33.8
vertex -40.9 142.3 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 142.3 29.8
vertex -39.8 143.6 33.8
vertex -39.8 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 142.3 29.8
vertex -41.2 142.3 33.8
vertex -39.8 143.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 144.7 29.8
vertex -41.9 144.4 33.8
vertex -42.1 143.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 144.7 29.8
vertex 42.2 143.7 33.8
vertex 40.1 144.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 143.7 33.8
vertex 40.8 144.7 29.8
vertex 42.2 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.9 142.3 33.8
vertex 39.9 143.4 29.8
vertex 40.1 144.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.9 143.4 29.8
vertex 40.9 142.3 33.8
vertex 41.1 142.3 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.9 142.3 33.8
vertex 40.1 144.4 33.8
vertex 42.2 143.7 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.1 142.3 29.8
vertex 42.2 143.7 33.8
vertex 42.2 143.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.2 143.7 33.8
vertex 41.1 142.3 29.8
vertex 40.9 142.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 144.7 29.8
vertex 40.1 144.4 33.8
vertex 39.9 143.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 64.7 29.8
vertex -39.8 63.6 33.8
vertex -41.9 64.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.8 63.6 33.8
vertex -41.2 64.7 29.8
vertex -39.8 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 62.3 33.8
vertex -41.9 64.4 33.8
vertex -39.8 63.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 62.3 33.8
vertex -42.1 63.4 29.8
vertex -41.9 64.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.1 63.4 29.8
vertex -41.2 62.3 33.8
vertex -40.9 62.3 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 62.3 29.8
vertex -39.8 63.6 33.8
vertex -39.8 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 62.3 29.8
vertex -41.2 62.3 33.8
vertex -39.8 63.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.2 64.7 29.8
vertex -41.9 64.4 33.8
vertex -42.1 63.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.1 62.3 29.8
vertex 42.3 63.3 33.8
vertex 42.2 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 64.7 29.8
vertex 42.3 63.3 33.8
vertex 40.3 64.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42.3 63.3 33.8
vertex 40.8 64.7 29.8
vertex 42.2 63.7 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.3 62.5 33.8
vertex 39.9 63.4 29.8
vertex 40.3 64.6 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.8 64.7 29.8
vertex 40.3 64.6 33.8
vertex 39.9 63.4 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.9 63.4 29.8
vertex 40.3 62.5 33.8
vertex 41.1 62.3 29.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.1 62.3 29.8
vertex 40.3 62.5 33.8
vertex 42.3 63.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.3 62.5 33.8
vertex 40.3 64.6 33.8
vertex 42.3 63.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 40.4 22.3
vertex -39 41.2 22.7
vertex -45.2 42.1 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 40.4 26.7
vertex -45.2 40.1 26.6
vertex -45.2 42.1 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 37.7 24.6
vertex -39 40.4 26.7
vertex -39 37.9 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 40.4 26.7
vertex -45.2 37.7 24.6
vertex -45.2 40.1 26.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 40.1 26.6
vertex -45.2 40.4 22.3
vertex -45.2 42.1 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 37.7 24.6
vertex -45.2 40.4 22.3
vertex -45.2 40.1 26.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 42 24.8
vertex -45.2 42.1 24.9
vertex -39 41.2 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 41.2 22.7
vertex -39 40.4 26.7
vertex -39 42 24.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 38.9 22.8
vertex -39 40.4 26.7
vertex -39 41.2 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 38.9 22.8
vertex -39 37.9 24.9
vertex -39 40.4 26.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 40.4 22.3
vertex -39 38.9 22.8
vertex -39 41.2 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 40.4 26.7
vertex -45.2 42.1 24.9
vertex -39 42 24.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 38.9 22.8
vertex -45.2 40.4 22.3
vertex -45.2 37.7 24.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 38.9 22.8
vertex -45.2 37.7 24.6
vertex -39 37.9 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 130.4 22.3
vertex -39 131.2 22.7
vertex -45.2 132.1 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 130.4 26.7
vertex -45.2 130.1 26.6
vertex -45.2 132.1 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 127.7 24.6
vertex -39 130.4 26.7
vertex -39 127.9 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 130.4 26.7
vertex -45.2 127.7 24.6
vertex -45.2 130.1 26.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 130.1 26.6
vertex -45.2 130.4 22.3
vertex -45.2 132.1 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 127.7 24.6
vertex -45.2 130.4 22.3
vertex -45.2 130.1 26.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 132 24.8
vertex -45.2 132.1 24.9
vertex -39 131.2 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 131.2 22.7
vertex -39 130.4 26.7
vertex -39 132 24.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 128.9 22.8
vertex -39 130.4 26.7
vertex -39 131.2 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 128.9 22.8
vertex -39 127.9 24.9
vertex -39 130.4 26.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 130.4 26.7
vertex -45.2 132.1 24.9
vertex -39 132 24.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 128.9 22.8
vertex -45.2 130.4 22.3
vertex -45.2 127.7 24.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.2 130.4 22.3
vertex -39 128.9 22.8
vertex -39 131.2 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39 128.9 22.8
vertex -45.2 127.7 24.6
vertex -39 127.9 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 40.5 22.5
vertex 45.2 41.1 26.2
vertex 45.2 42.1 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 40.5 22.5
vertex 45.2 38.8 26.3
vertex 45.2 41.1 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 38.2 23.3
vertex 45.2 38.8 26.3
vertex 45.2 40.5 22.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 38.2 23.3
vertex 39 40.9 22.4
vertex 39 37.9 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 38.2 23.3
vertex 39 37.9 24.1
vertex 45.2 38.8 26.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 40.9 22.4
vertex 45.2 40.5 22.5
vertex 45.2 42.1 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 39.2 26.5
vertex 45.2 41.1 26.2
vertex 45.2 38.8 26.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 41.1 26.2
vertex 39 39.2 26.5
vertex 39 41.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 40.9 22.4
vertex 45.2 42.1 24.1
vertex 39 41.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 41.1 26.2
vertex 39 41.8 25.7
vertex 45.2 42.1 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 40.9 22.4
vertex 45.2 38.2 23.3
vertex 45.2 40.5 22.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 39.2 26.5
vertex 45.2 38.8 26.3
vertex 39 37.9 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 39.2 26.5
vertex 39 40.9 22.4
vertex 39 41.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 39.2 26.5
vertex 39 37.9 24.1
vertex 39 40.9 22.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 130.5 22.5
vertex 45.2 131.1 26.2
vertex 45.2 132.1 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 130.5 22.5
vertex 45.2 128.8 26.3
vertex 45.2 131.1 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 128.2 23.3
vertex 45.2 128.8 26.3
vertex 45.2 130.5 22.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 128.2 23.3
vertex 39 130.9 22.4
vertex 39 127.9 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 128.2 23.3
vertex 39 127.9 24.1
vertex 45.2 128.8 26.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 130.9 22.4
vertex 45.2 130.5 22.5
vertex 45.2 132.1 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 129.2 26.5
vertex 45.2 131.1 26.2
vertex 45.2 128.8 26.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 131.1 26.2
vertex 39 129.2 26.5
vertex 39 131.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 130.9 22.4
vertex 45.2 132.1 24.1
vertex 39 131.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 131.1 26.2
vertex 39 131.8 25.7
vertex 45.2 132.1 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 130.9 22.4
vertex 45.2 128.2 23.3
vertex 45.2 130.5 22.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 129.2 26.5
vertex 45.2 128.8 26.3
vertex 39 127.9 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 129.2 26.5
vertex 39 130.9 22.4
vertex 39 131.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 129.2 26.5
vertex 39 127.9 24.1
vertex 39 130.9 22.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.8 4.8 42
vertex 44.7 2.6 35
vertex 43.8 2.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.7 2.6 35
vertex 45.8 4.8 42
vertex 46 6 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46 6 35
vertex 46 166 42
vertex 45.7 167.8 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 46 166 42
vertex 46 6 35
vertex 45.8 4.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45 169 42
vertex 45.7 167.8 35
vertex 46 166 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45 169 42
vertex 43.2 169.8 35
vertex 45.7 167.8 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43.2 169.8 35
vertex 45 169 42
vertex 42 170 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.7 169.4 35
vertex 42 170 42
vertex -43.8 169.7 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 170 42
vertex -44.7 169.4 35
vertex 43.2 169.8 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 167.2 42
vertex -44.7 169.4 35
vertex -43.8 169.7 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.7 169.4 35
vertex -45.8 167.2 42
vertex -46 166 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -46 6 42
vertex -46 166 35
vertex -45.8 167.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -46 166 35
vertex -46 6 42
vertex -45.7 4.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45 3 42
vertex -45.7 4.2 35
vertex -46 6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45 3 42
vertex -43.2 2.2 35
vertex -45.7 4.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 2.2 35
vertex -45 3 42
vertex -42 2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.7 2.6 35
vertex -42 2 42
vertex 43.8 2.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2 42
vertex 44.7 2.6 35
vertex -43.2 2.2 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 21.6 35
vertex -42.9 23.3 33.8
vertex -42.3 24 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.9 23.3 33.8
vertex -43.3 21.6 35
vertex -43.2 22 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.7 23.9 35
vertex -38.8 22.9 33.8
vertex -38.6 21.5 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.5 19.6 35
vertex -39.6 19.9 33.8
vertex -42.6 20.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.6 19.9 33.8
vertex -41.5 19.6 35
vertex -38.6 21.5 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42.3 24 35
vertex -42.9 23.3 33.8
vertex -40.9 24.3 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.6 19.9 33.8
vertex -38.6 21.5 35
vertex -38.8 22.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40.9 24.3 33.8
vertex -39.7 23.9 35
vertex -42.3 24 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.7 23.9 35
vertex -40.9 24.3 33.8
vertex -38.8 22.9 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.5 19.6 35
vertex -42.6 20.4 33.8
vertex -43.3 21.6 35
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.2 22 33.8
vertex -43.3 21.6 35
vertex -42.6 20.4 33.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.4 141 42
vertex -28.3 55.6 39
vertex -28.3 139.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 55.6 39
vertex -29.4 141 42
vertex -29.4 54.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 139.9 39
vertex 29.4 141 42
vertex -29.4 141 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.4 141 42
vertex -28.3 139.9 39
vertex 28.3 139.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 55.6 39
vertex 29.4 141 42
vertex 28.3 139.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.4 141 42
vertex 28.3 55.6 39
vertex 29.4 54.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 55.6 39
vertex -29.4 54.5 42
vertex 29.4 54.5 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.4 54.5 42
vertex 28.3 55.6 39
vertex -28.3 55.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.8 30.9 39
vertex 1.5 32.2 41
vertex 0.9 32.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 32.2 41
vertex 1.8 30.9 39
vertex 0.9 30.3 40.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 32.9 39
vertex 1.5 32.2 41
vertex -0.6 33.1 40.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.4 30.7 41
vertex -1.7 32.2 39
vertex -0.6 33.1 40.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 30.3 40.9
vertex 1.8 30.9 39
vertex -0.3 30 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.6 33.1 40.9
vertex -1.7 32.2 39
vertex 0.9 32.9 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 32.2 39
vertex -1.4 30.7 41
vertex -0.3 30 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.3 30 39
vertex -1.4 30.7 41
vertex 0.9 30.3 40.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.4 30.7 41
vertex -0.5 28.9 42
vertex 0.9 30.3 40.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 34.3 42
vertex -2.6 32.1 42
vertex -0.6 33.1 40.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.4 30.7 41
vertex -2.6 32.1 42
vertex -0.5 28.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 34.3 42
vertex -0.6 33.1 40.9
vertex 1.5 32.2 41
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 30.3 40.9
vertex -0.5 28.9 42
vertex 2.6 31.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.6 33.1 40.9
vertex -2.6 32.1 42
vertex -1.4 30.7 41
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 30.3 40.9
vertex 2.6 31.1 42
vertex 1.5 32.2 41
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 34.3 42
vertex 1.5 32.2 41
vertex 2.6 31.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 9.5 8
vertex -37.6 9.6 3
vertex -38 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.3 8.8 8
vertex -31.1 8.9 3
vertex -32 10 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31 7.5 8
vertex -31.1 8.9 3
vertex -31.3 8.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 4.3 3
vertex -32 5 8
vertex -33.2 4.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 5 8
vertex -33.2 4.3 3
vertex -32 5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 9.6 3
vertex -37.5 9.5 8
vertex -35.1 11 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.3 6.2 8
vertex -31.1 8.9 3
vertex -31 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.1 8.9 3
vertex -31.3 6.2 8
vertex -31.3 6.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 4 3
vertex -33.2 4.3 8
vertex -35.3 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 4.3 8
vertex -35.1 4 3
vertex -33.2 4.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.2 6.2 8
vertex -31 7.5 8
vertex -0.5 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.3 6.2 8
vertex -0.2 6.2 8
vertex 0.5 5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 5 8
vertex 0.5 5 8
vertex 1.7 4.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 4.3 8
vertex 1.7 4.3 8
vertex 3 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.2 6.2 8
vertex -31.3 6.2 8
vertex -31 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 5 8
vertex -32 5 8
vertex -31.3 6.2 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.7 4.3 8
vertex -33.2 4.3 8
vertex -32 5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 4.3 8
vertex 3 4 8
vertex -35.3 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 4 8
vertex 41.5 101.5 8
vertex 42 103.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 4 8
vertex 38.3 99.8 8
vertex 41.5 101.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.9 100.1 8
vertex 38.3 99.8 8
vertex 42 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 99.8 8
vertex 28.9 100.1 8
vertex 34.8 102.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 102.9 8
vertex 34.8 102.8 8
vertex 28.9 100.1 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.3 10.7 8
vertex 28.9 100.1 8
vertex 42 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.9 100.1 8
vertex 4.3 10.7 8
vertex 26.2 100.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 11 8
vertex 26.2 100.3 8
vertex 4.3 10.7 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.2 100.3 8
vertex 3 11 8
vertex 25 101 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 4 8
vertex 5.6 4.9 8
vertex 6.3 8.9 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.6 4.9 8
vertex 42 4 8
vertex 3 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.6 106.6 8
vertex 42 114 8
vertex 42 103.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.5 106.5 8
vertex 42 114 8
vertex 40.6 106.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 106.6 8
vertex 34.8 102.8 8
vertex 31 102.9 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.8 102.8 8
vertex 29.6 106.6 8
vertex 36.5 106.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.5 106.5 8
vertex 29.6 106.6 8
vertex 42 114 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.5 106.5 8
vertex 42 114 8
vertex 29.6 106.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.3 10.7 8
vertex 42 4 8
vertex 6.3 8.9 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.7 10.7 8
vertex 25 101 8
vertex 3 11 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 114 8
vertex 25 101 8
vertex 1.7 10.7 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 101 8
vertex -38 114 8
vertex 23.8 103.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 10.7 8
vertex 1.7 10.7 8
vertex 0.5 10 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 10 8
vertex 0.5 10 8
vertex -0.2 8.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31 7.5 8
vertex -0.2 8.8 8
vertex -0.5 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.3 8.8 8
vertex -0.2 8.8 8
vertex -31 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 10 8
vertex -0.2 8.8 8
vertex -31.3 8.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 10 8
vertex -32 10 8
vertex -33.2 10.7 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.7 10.7 8
vertex -33.2 10.7 8
vertex -38 114 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 114 8
vertex -33.2 10.7 8
vertex -35.1 11 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 114 8
vertex -35.1 11 8
vertex -37.5 9.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.5 106.5 8
vertex -38 114 8
vertex 42 114 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23.8 103.3 8
vertex -38 114 8
vertex 25.5 106.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 114 8
vertex -37.5 9.5 8
vertex -38 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33 6 8
vertex -35.4 9.6 8
vertex -32.5 8.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.1 5.9 8
vertex -35.4 9.6 8
vertex -33 6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 6 8
vertex 2.1 9.6 8
vertex 5 8.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.4 5.9 8
vertex 2.1 9.6 8
vertex 4.5 6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 102 8
vertex 26.6 105.6 8
vertex 29.5 104.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.9 101.9 8
vertex 26.6 105.6 8
vertex 29 102 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40 102 8
vertex 37.6 105.6 8
vertex 40.5 104.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.9 101.9 8
vertex 37.6 105.6 8
vertex 40 102 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 5 8
vertex -31.3 6.2 3
vertex -31.3 6.2 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.3 6.2 3
vertex -32 5 8
vertex -32 5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 10.7 3
vertex -35.1 11 8
vertex -33.2 10.7 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 11 8
vertex -33.2 10.7 3
vertex -34.5 11 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 11 8
vertex -34.5 11 3
vertex -37.6 9.6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.1 8.9 3
vertex -33.2 10.7 8
vertex -32 10 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 10.7 8
vertex -31.1 8.9 3
vertex -33.2 10.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 5.5 3
vertex -38 7.5 8
vertex -37.6 9.6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 7.5 8
vertex -37.5 5.5 3
vertex -37.2 4.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 6 0
vertex 2.2 39.7 0
vertex 48 166 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 39.7 0
vertex 4.2 31 0
vertex 2.3 33.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.6 40.6 0
vertex 48 166 0
vertex 2.2 39.7 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 0
vertex 3 147 0
vertex 4.4 150.2 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 0
vertex 1.6 40.6 0
vertex 3 147 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 147 0
vertex 1.6 40.6 0
vertex 1.6 146.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.9 41.1 0
vertex 1.6 146.1 0
vertex 1.6 40.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 41.2 0
vertex 1.6 146.1 0
vertex 0.9 41.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 41.2 0
vertex 0 145.8 0
vertex 1.6 146.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.9 41.1 0
vertex 0 145.8 0
vertex 0 41.2 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.6 146.1 0
vertex -0.9 41.1 0
vertex -1.6 40.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.9 41.1 0
vertex -1.6 146.1 0
vertex 0 145.8 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 166 0
vertex -1.6 40.6 0
vertex -2.2 39.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 30.8 0
vertex -2.2 39.6 0
vertex -2.4 33.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.6 40.6 0
vertex -4.5 149.1 0
vertex -1.6 146.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.2 39.6 0
vertex -4.2 30.8 0
vertex -47.9 4.7 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.6 40.6 0
vertex -48 166 0
vertex -4.5 149.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 0 0
vertex 48 6 0
vertex 46.4 1.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 39.7 0
vertex 48 6 0
vertex 4.2 31 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 172 0
vertex 48 166 0
vertex 4.4 150.2 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 27.6 0
vertex 48 6 0
vertex 42 0 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 166 0
vertex 42 172 0
vertex 46.5 170.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 6 0
vertex 3.6 27.6 0
vertex 4.2 31 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 0 0
vertex 0.7 25.7 0
vertex 3.6 27.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 0
vertex 0.7 25.7 0
vertex 42 0 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.3 27 0
vertex -47.9 4.7 0
vertex -4.2 30.8 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -47.9 4.7 0
vertex -3.3 27 0
vertex -42 0 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.7 25.7 0
vertex -42 0 0
vertex -3.3 27 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 160.4 0
vertex 4.4 150.2 0
vertex 2.3 153.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.4 150.2 0
vertex 1.9 160.4 0
vertex 42 172 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 160.9 0
vertex 42 172 0
vertex 1.9 160.4 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 149.1 0
vertex -1.7 160.9 0
vertex -2.4 153.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 172 0
vertex -1.7 160.9 0
vertex -4.5 149.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.2 39.6 0
vertex -47.9 4.7 0
vertex -48 166 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 160.9 0
vertex -42 172 0
vertex 42 172 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 172 0
vertex -4.5 149.1 0
vertex -48 166 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -47.9 4.7 0
vertex -42 0 0
vertex -45.3 0.8 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 172 0
vertex -48 166 0
vertex -46.4 170.4 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 5.5 3
vertex -35.3 4 8
vertex -37.2 4.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 4 8
vertex -37.5 5.5 3
vertex -35.1 4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 103.5 8
vertex 41.9 104.9 3
vertex 40.6 106.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.6 106.6 8
vertex 41.9 104.9 3
vertex 38.3 107.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.1 100.9 3
vertex 41.5 101.5 8
vertex 38.3 99.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.5 106.5 8
vertex 35.6 105.5 3
vertex 34.8 102.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 107.2 3
vertex 36.5 106.5 8
vertex 40.6 106.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.5 106.5 8
vertex 38.3 107.2 3
vertex 35.6 105.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.5 101.5 8
vertex 41.9 104.9 3
vertex 42 103.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.9 104.9 3
vertex 41.5 101.5 8
vertex 41.1 100.9 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 99.8 8
vertex 37.9 100 3
vertex 41.1 100.9 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.1 102.1 3
vertex 34.8 102.8 8
vertex 35.6 105.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.1 102.1 3
vertex 38.3 99.8 8
vertex 34.8 102.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 99.8 8
vertex 35.1 102.1 3
vertex 37.9 100 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 10.5 3
vertex 6.3 8.9 8
vertex 6.2 8.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.2 8.8 3
vertex 6.3 8.9 8
vertex 6.1 5.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 10.5 3
vertex 4.3 10.7 8
vertex 6.3 8.9 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.5 7.5 8
vertex -0.7 8.2 3
vertex -0.2 6.2 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 10 8
vertex -0.7 8.2 3
vertex -0.2 8.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.7 4.3 3
vertex 3 4 8
vertex 1.7 4.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 4 8
vertex 1.7 4.3 3
vertex 3 4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 11 3
vertex 1.7 10.7 8
vertex 3 11 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.6 4.9 8
vertex 6.1 5.4 3
vertex 6.3 8.9 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 5 3
vertex -0.2 6.2 8
vertex -0.7 8.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.2 6.2 8
vertex 0.5 5 3
vertex 0.5 5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 4 3
vertex 5.6 4.9 8
vertex 3 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.6 4.9 8
vertex 3 4 3
vertex 6.1 5.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.2 8.8 8
vertex -0.7 8.2 3
vertex -0.5 7.5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 10.5 3
vertex 3 11 8
vertex 4.3 10.7 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 11 8
vertex 5 10.5 3
vertex 2.2 11 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 11 3
vertex 0.5 10 8
vertex 1.7 10.7 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 10 8
vertex 2.2 11 3
vertex -0.7 8.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 5 3
vertex 1.7 4.3 8
vertex 0.5 5 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.7 4.3 8
vertex 0.5 5 3
vertex 1.7 4.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 102.9 8
vertex 30.1 106.1 3
vertex 29.6 106.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.1 106.1 3
vertex 31 102.9 8
vertex 30.6 101.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24.3 102.2 3
vertex 23.8 103.3 8
vertex 24 103.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24.3 104.8 3
vertex 25.5 106.5 8
vertex 25 106 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.5 106.5 8
vertex 24.3 104.8 3
vertex 23.8 103.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.1 100.1 3
vertex 28.9 100.1 8
vertex 26.2 100.3 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 106.6 8
vertex 30.1 106.1 3
vertex 27.5 107 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.5 107 3
vertex 25.5 106.5 8
vertex 29.6 106.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.5 106.5 8
vertex 27.5 107 3
vertex 26.2 106.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.9 100.1 8
vertex 30.6 101.4 3
vertex 31 102.9 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.1 100.1 3
vertex 23.8 103.3 8
vertex 24.3 102.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23.8 103.3 8
vertex 26.1 100.1 3
vertex 25 101 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.9 100.1 8
vertex 26.1 100.1 3
vertex 30.6 101.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 103.5 3
vertex 23.8 103.3 8
vertex 24.3 104.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.5 106.5 8
vertex 26.2 106.7 3
vertex 25 106 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.1 100.1 3
vertex 26.2 100.3 8
vertex 25 101 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 145.8 3
vertex 25 106 3
vertex 1.6 146.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 103.5 3
vertex 3.6 41.4 3
vertex 4.2 39 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 106 3
vertex 0 145.8 3
vertex 24.3 104.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.6 146.1 3
vertex 24.3 104.8 3
vertex 0 145.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 103.5 3
vertex -0.9 43.5 3
vertex 3.6 41.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24.3 104.8 3
vertex -1.6 146.1 3
vertex 24 103.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 148 3
vertex 24 103.5 3
vertex -1.6 146.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.9 43.5 3
vertex 24 103.5 3
vertex -3.9 148 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 148 3
vertex -45.5 166 3
vertex -0.9 43.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.9 43.5 3
vertex -45.5 166 3
vertex -3.9 40.6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 166 3
vertex 38.3 107.2 3
vertex 41.9 104.9 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 166 3
vertex 4.1 148.7 3
vertex 38.3 107.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 107.2 3
vertex 30.1 106.1 3
vertex 35.6 105.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.1 102.1 3
vertex 30.1 106.1 3
vertex 30.6 101.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.6 105.5 3
vertex 30.1 106.1 3
vertex 35.1 102.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 107.2 3
vertex 27.5 107 3
vertex 30.1 106.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 107.2 3
vertex 4.1 148.7 3
vertex 27.5 107 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 147 3
vertex 27.5 107 3
vertex 4.1 148.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 2.5 3
vertex 6.2 8.8 3
vertex 6.1 5.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24.3 102.2 3
vertex 3.9 28 3
vertex 6.2 8.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.6 146.1 3
vertex 26.2 106.7 3
vertex 3 147 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.5 107 3
vertex 3 147 3
vertex 26.2 106.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.1 148.7 3
vertex 42 169.5 3
vertex 3.9 161 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 169.5 3
vertex 0.7 163.3 3
vertex 3.9 161 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 3
vertex -3.9 148 3
vertex -3.6 161.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 9.6 3
vertex -3.9 40.6 3
vertex -45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.5 11 3
vertex -3.9 40.6 3
vertex -37.6 9.6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 27.2 3
vertex -33.2 10.7 3
vertex -31.1 8.9 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 39 3
vertex -33.2 10.7 3
vertex -3.7 27.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 40.6 3
vertex -34.5 11 3
vertex -4.2 39 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 10.7 3
vertex -4.2 39 3
vertex -34.5 11 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 6 3
vertex -37.6 9.6 3
vertex -45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 148 3
vertex -42 169.5 3
vertex -45.5 166 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.7 163.3 3
vertex -42 169.5 3
vertex -3.6 161.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 169.5 3
vertex 0.7 163.3 3
vertex 42 169.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 169.5 3
vertex 45.5 166 3
vertex 45.2 167.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 166 3
vertex 41.9 104.9 3
vertex 45.5 6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 169.5 3
vertex 45.2 167.3 3
vertex 44.5 168.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.1 100.9 3
vertex 45.5 6 3
vertex 41.9 104.9 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 169.5 3
vertex 44.5 168.5 3
vertex 43.3 169.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.1 148.7 3
vertex 45.5 166 3
vertex 42 169.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.9 100 3
vertex 45.5 6 3
vertex 41.1 100.9 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.1 100.1 3
vertex 45.5 6 3
vertex 37.9 100 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.2 8.8 3
vertex 45.5 6 3
vertex 26.1 100.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.2 8.8 3
vertex 42 2.5 3
vertex 45.5 6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.5 3.5 3
vertex 42 2.5 3
vertex 43.3 2.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.6 101.4 3
vertex 37.9 100 3
vertex 35.1 102.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.1 100.1 3
vertex 37.9 100 3
vertex 30.6 101.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 6 3
vertex 42 2.5 3
vertex 45.2 4.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.2 8.8 3
vertex 26.1 100.1 3
vertex 24.3 102.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 39 3
vertex 24.3 102.2 3
vertex 24 103.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.2 4.7 3
vertex 42 2.5 3
vertex 44.5 3.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 4 3
vertex 42 2.5 3
vertex 6.1 5.4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.1 8.9 3
vertex -0.7 8.2 3
vertex -3.7 27.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.3 6.2 3
vertex -0.7 8.2 3
vertex -31.1 8.9 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.7 8.2 3
vertex -31.3 6.2 3
vertex 0.5 5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 5 3
vertex 0.5 5 3
vertex -31.3 6.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.5 5 3
vertex -32 5 3
vertex 1.7 4.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 4.3 3
vertex 1.7 4.3 3
vertex -32 5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.7 4.3 3
vertex -33.2 4.3 3
vertex 3 4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.1 4 3
vertex 3 4 3
vertex -33.2 4.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 3
vertex 3 4 3
vertex -35.1 4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 4 3
vertex -42 2.5 3
vertex 42 2.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.5 5.5 3
vertex -42 2.5 3
vertex -35.1 4 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 9.6 3
vertex -42 2.5 3
vertex -37.5 5.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 3
vertex -42 169.5 3
vertex -43.3 169.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 3
vertex -43.3 169.2 3
vertex -44.5 168.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 9.6 3
vertex -45.5 6 3
vertex -42 2.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 166 3
vertex -44.5 168.5 3
vertex -45.2 167.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 3
vertex -45.5 6 3
vertex -43.3 2.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.3 2.8 3
vertex -45.5 6 3
vertex -44.5 3.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.5 3.5 3
vertex -45.5 6 3
vertex -45.2 4.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.2 106.7 3
vertex 1.6 146.1 3
vertex 25 106 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24.3 102.2 3
vertex 4.2 39 3
vertex 3.9 28 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.2 8.8 3
vertex 3.9 28 3
vertex 5 10.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 25.8 3
vertex 5 10.5 3
vertex 3.9 28 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 10.5 3
vertex 1 25.8 3
vertex 2.2 11 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 27.2 3
vertex 2.2 11 3
vertex 1 25.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 11 3
vertex -3.7 27.2 3
vertex -0.7 8.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.1 5.9 8
vertex -36.6 7.1 2.3
vertex -35.4 9.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.5 8.3 8
vertex -32.4 7.9 2.3
vertex -33 6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 5.3 2.3
vertex -33 6 8
vertex -32.4 7.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.9 9.7 2.3
vertex -35.4 9.6 8
vertex -36.6 7.1 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.9 9.7 2.3
vertex -32.5 8.3 8
vertex -35.4 9.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32.5 8.3 8
vertex -34.9 9.7 2.3
vertex -32.4 7.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.1 5.3 2.3
vertex -36.1 5.9 8
vertex -33 6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.9 9.7 2.3
vertex -34.1 5.3 2.3
vertex -32.4 7.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.9 9.7 2.3
vertex -36.6 7.1 2.3
vertex -34.1 5.3 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.1 5.9 8
vertex -34.1 5.3 2.3
vertex -36.6 7.1 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 105.6 2.3
vertex 40.5 104.3 8
vertex 37.6 105.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.5 104.3 8
vertex 37.6 105.6 2.3
vertex 40.6 103.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.9 101.3 2.3
vertex 40 102 8
vertex 40.6 103.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 40.5 104.3 8
vertex 40.6 103.9 2.3
vertex 40 102 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.9 101.3 2.3
vertex 36.9 101.9 8
vertex 40 102 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.9 101.9 8
vertex 37.6 105.6 2.3
vertex 37.6 105.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 105.6 2.3
vertex 36.9 101.9 8
vertex 36.6 102.7 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.9 101.9 8
vertex 38.9 101.3 2.3
vertex 36.6 102.7 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 105.6 2.3
vertex 38.9 101.3 2.3
vertex 40.6 103.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 105.6 2.3
vertex 36.6 102.7 2.3
vertex 38.9 101.3 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.1 9.6 2.3
vertex 5 8.3 8
vertex 2.1 9.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 8.3 8
vertex 2.1 9.6 2.3
vertex 5.1 7.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.4 5.3 2.3
vertex 4.5 6 8
vertex 5.1 7.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 8.3 8
vertex 5.1 7.9 2.3
vertex 4.5 6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.4 5.3 2.3
vertex 1.4 5.9 8
vertex 4.5 6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.4 5.9 8
vertex 2.1 9.6 2.3
vertex 2.1 9.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.1 9.6 2.3
vertex 1.4 5.9 8
vertex 1.1 6.7 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.4 5.9 8
vertex 3.4 5.3 2.3
vertex 1.1 6.7 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.1 9.6 2.3
vertex 3.4 5.3 2.3
vertex 5.1 7.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.1 9.6 2.3
vertex 1.1 6.7 2.3
vertex 3.4 5.3 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.6 105.6 2.3
vertex 29.5 104.3 8
vertex 26.6 105.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.5 104.3 8
vertex 26.6 105.6 2.3
vertex 29.6 103.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.9 101.3 2.3
vertex 29 102 8
vertex 29.6 103.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.5 104.3 8
vertex 29.6 103.9 2.3
vertex 29 102 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.9 101.3 2.3
vertex 25.9 101.9 8
vertex 29 102 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.9 101.9 8
vertex 26.6 105.6 2.3
vertex 26.6 105.6 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.6 105.6 2.3
vertex 25.9 101.9 8
vertex 25.6 102.7 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25.9 101.9 8
vertex 27.9 101.3 2.3
vertex 25.6 102.7 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.6 105.6 2.3
vertex 27.9 101.3 2.3
vertex 29.6 103.9 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.6 105.6 2.3
vertex 25.6 102.7 2.3
vertex 27.9 101.3 2.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 169.5 7.3
vertex -26.5 172 11.7
vertex -29.5 172 6.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.5 172 11.7
vertex -28.3 169.5 7.3
vertex -27 169.5 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -27 169.5 14.5
vertex -30.5 172 18.1
vertex -26.5 172 11.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 172 5.7
vertex -28.3 169.5 7.3
vertex -29.5 172 6.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 169.5 7.3
vertex -34 172 5.7
vertex -33 169.5 5.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.3 172 8.4
vertex -37.6 169.5 7.4
vertex -34 172 5.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.6 169.5 17.3
vertex -39.2 172 13.5
vertex -36.5 172 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.2 172 13.5
vertex -36.6 169.5 17.3
vertex -39.3 169.5 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.6 169.5 17.3
vertex -30.5 172 18.1
vertex -31.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.5 172 18.1
vertex -36.6 169.5 17.3
vertex -36.5 172 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -39.3 169.5 13
vertex -38.3 172 8.4
vertex -39.2 172 13.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38.3 172 8.4
vertex -39.3 169.5 13
vertex -37.6 169.5 7.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -31.5 169.5 18.2
vertex -30.5 172 18.1
vertex -27 169.5 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33 169.5 5.8
vertex -34 172 5.7
vertex -37.6 169.5 7.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.8 172 8.5
vertex -8.5 169.5 5.9
vertex -4.5 169.5 12.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 169.5 12.3
vertex -4.7 172 13
vertex -5.8 172 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.6 172 6.2
vertex -8.5 169.5 5.9
vertex -5.8 172 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 169.5 12.3
vertex -8.5 172 18.1
vertex -4.7 172 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.5 172 18.1
vertex -4.5 169.5 12.3
vertex -7.5 169.5 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -13.5 169.5 18.1
vertex -8.5 172 18.1
vertex -7.5 169.5 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -12 172 5.7
vertex -8.5 169.5 5.9
vertex -8.6 172 6.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.1 172 9.5
vertex -13.4 169.5 6.2
vertex -12 172 5.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -13.4 169.5 6.2
vertex -17.1 172 9.5
vertex -16.2 169.5 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -15.6 172 16.6
vertex -13.5 169.5 18.1
vertex -17.3 169.5 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.5 172 18.1
vertex -13.5 169.5 18.1
vertex -15.6 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.1 172 9.5
vertex -17.3 169.5 13
vertex -16.2 169.5 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -8.5 169.5 5.9
vertex -12 172 5.7
vertex -13.4 169.5 6.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 169.5 13
vertex -17.1 172 9.5
vertex -15.6 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7.4 169.5 17.3
vertex 13.5 172 18.1
vertex 12.5 169.5 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13.5 172 18.1
vertex 7.4 169.5 17.3
vertex 6.4 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 169.5 14.5
vertex 13.5 172 18.1
vertex 17.5 172 11.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 169.5 7.3
vertex 17.5 172 11.7
vertex 14.5 172 6.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.5 172 11.7
vertex 15.7 169.5 7.3
vertex 17 169.5 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 172 5.8
vertex 15.7 169.5 7.3
vertex 14.5 172 6.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 169.5 7.3
vertex 11 172 5.8
vertex 8.5 169.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 169.5 11.7
vertex 4.9 172 9.5
vertex 6.4 172 16.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 12.5 169.5 18.2
vertex 13.5 172 18.1
vertex 17 169.5 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.9 172 9.5
vertex 4.5 169.5 11.7
vertex 8.5 169.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 8.6 172 6.2
vertex 8.5 169.5 6
vertex 11 172 5.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.9 172 9.5
vertex 8.5 169.5 6
vertex 8.6 172 6.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 6.4 172 16.6
vertex 7.4 169.5 17.3
vertex 4.5 169.5 11.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.2 169.5 13.5
vertex 36.6 172 17.3
vertex 39.3 172 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.6 172 17.3
vertex 39.2 169.5 13.5
vertex 36.5 169.5 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 169.5 8.4
vertex 39.3 172 13
vertex 37.6 172 7.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39.3 172 13
vertex 38.3 169.5 8.4
vertex 39.2 169.5 13.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 38.3 169.5 8.4
vertex 37.6 172 7.4
vertex 32.7 169.5 5.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32 172 5.7
vertex 32.7 169.5 5.5
vertex 37.6 172 7.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.7 172 8.4
vertex 32.7 169.5 5.5
vertex 32 172 5.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 32.7 169.5 5.5
vertex 27.7 172 8.4
vertex 27.8 169.5 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 26.7 169.5 13
vertex 27.7 172 8.4
vertex 27 172 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27.7 172 8.4
vertex 26.7 169.5 13
vertex 27.8 169.5 8.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 172 14.5
vertex 30.5 169.5 18.1
vertex 26.7 169.5 13
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.5 169.5 18.1
vertex 36.6 172 17.3
vertex 36.5 169.5 17.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.6 172 17.3
vertex 30.5 169.5 18.1
vertex 31.5 172 18.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31.5 172 18.2
vertex 30.5 169.5 18.1
vertex 27 172 14.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 0 6
vertex -42 2.5 19
vertex -42 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 19
vertex -42 0 6
vertex -42 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 0.4 19
vertex -42 2.5 19
vertex -42 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 19
vertex -44 0.4 19
vertex -43.9 3.1 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 0.4 6
vertex -42 2.5 6
vertex -43.9 3 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -42 2.5 6
vertex -44 0.4 6
vertex -42 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44 0.4 19
vertex -43.9 3 6
vertex -43.9 3.1 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43.9 3 6
vertex -44 0.4 19
vertex -44 0.4 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 0 6
vertex -38 2.5 19
vertex -38 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 2.5 19
vertex -38 0 6
vertex -38 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 0 19
vertex -38 2.5 19
vertex -38 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 2.5 19
vertex -40 0 19
vertex -40 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 2.5 6
vertex -38 0 6
vertex -38 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 0 6
vertex -40 2.5 6
vertex -40 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 0 19
vertex -40 2.5 6
vertex -40 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -40 2.5 6
vertex -40 0 19
vertex -40 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 0 6
vertex -34 2.5 19
vertex -34 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 2.5 19
vertex -34 0 6
vertex -34 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 0 19
vertex -34 2.5 19
vertex -34 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 2.5 19
vertex -36 0 19
vertex -36 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 2.5 6
vertex -34 0 6
vertex -34 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 0 6
vertex -36 2.5 6
vertex -36 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 0 19
vertex -36 2.5 6
vertex -36 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 2.5 6
vertex -36 0 19
vertex -36 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 0 6
vertex -30 2.5 19
vertex -30 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 2.5 19
vertex -30 0 6
vertex -30 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 0 19
vertex -30 2.5 19
vertex -30 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 2.5 19
vertex -32 0 19
vertex -32 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 2.5 6
vertex -30 0 6
vertex -30 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 0 6
vertex -32 2.5 6
vertex -32 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 0 19
vertex -32 2.5 6
vertex -32 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -32 2.5 6
vertex -32 0 19
vertex -32 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 0 6
vertex 3 2.5 19
vertex 3 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 2.5 19
vertex 3 0 6
vertex 3 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 0 19
vertex 3 2.5 19
vertex 3 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 2.5 19
vertex 1 0 19
vertex 1 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 2.5 6
vertex 3 0 6
vertex 3 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 0 6
vertex 1 2.5 6
vertex 1 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 0 19
vertex 1 2.5 6
vertex 1 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 2.5 6
vertex 1 0 19
vertex 1 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 0 6
vertex 7 2.5 19
vertex 7 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 2.5 19
vertex 7 0 6
vertex 7 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 0 19
vertex 7 2.5 19
vertex 7 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 2.5 19
vertex 5 0 19
vertex 5 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 2.5 6
vertex 7 0 6
vertex 7 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 7 0 6
vertex 5 2.5 6
vertex 5 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 0 19
vertex 5 2.5 6
vertex 5 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5 2.5 6
vertex 5 0 19
vertex 5 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 0 6
vertex 11 2.5 19
vertex 11 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 2.5 19
vertex 11 0 6
vertex 11 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 0 19
vertex 11 2.5 19
vertex 11 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 2.5 19
vertex 9 0 19
vertex 9 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 2.5 6
vertex 11 0 6
vertex 11 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 11 0 6
vertex 9 2.5 6
vertex 9 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 0 19
vertex 9 2.5 6
vertex 9 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 9 2.5 6
vertex 9 0 19
vertex 9 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 0 6
vertex 15 2.5 19
vertex 15 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 2.5 19
vertex 15 0 6
vertex 15 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 0 19
vertex 15 2.5 19
vertex 15 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 2.5 19
vertex 13 0 19
vertex 13 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 2.5 6
vertex 15 0 6
vertex 15 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 0 6
vertex 13 2.5 6
vertex 13 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 0 19
vertex 13 2.5 6
vertex 13 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 2.5 6
vertex 13 0 19
vertex 13 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 0 6
vertex 19 2.5 19
vertex 19 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 2.5 19
vertex 19 0 6
vertex 19 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 0 19
vertex 19 2.5 19
vertex 19 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 2.5 19
vertex 17 0 19
vertex 17 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 2.5 6
vertex 19 0 6
vertex 19 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 0 6
vertex 17 2.5 6
vertex 17 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 0 19
vertex 17 2.5 6
vertex 17 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 2.5 6
vertex 17 0 19
vertex 17 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 0 6
vertex 23 2.5 19
vertex 23 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 2.5 19
vertex 23 0 6
vertex 23 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 0 19
vertex 23 2.5 19
vertex 23 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 2.5 19
vertex 21 0 19
vertex 21 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 2.5 6
vertex 23 0 6
vertex 23 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 23 0 6
vertex 21 2.5 6
vertex 21 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 0 19
vertex 21 2.5 6
vertex 21 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 2.5 6
vertex 21 0 19
vertex 21 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 0 6
vertex 27 2.5 19
vertex 27 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 2.5 19
vertex 27 0 6
vertex 27 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 0 19
vertex 27 2.5 19
vertex 27 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 2.5 19
vertex 25 0 19
vertex 25 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 2.5 6
vertex 27 0 6
vertex 27 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 27 0 6
vertex 25 2.5 6
vertex 25 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 0 19
vertex 25 2.5 6
vertex 25 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 25 2.5 6
vertex 25 0 19
vertex 25 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 0 6
vertex 31 2.5 19
vertex 31 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 2.5 19
vertex 31 0 6
vertex 31 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 0 19
vertex 31 2.5 19
vertex 31 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 2.5 19
vertex 29 0 19
vertex 29 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 2.5 6
vertex 31 0 6
vertex 31 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 31 0 6
vertex 29 2.5 6
vertex 29 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 0 19
vertex 29 2.5 6
vertex 29 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29 2.5 6
vertex 29 0 19
vertex 29 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 0 6
vertex 35 2.5 19
vertex 35 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 2.5 19
vertex 35 0 6
vertex 35 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 0 19
vertex 35 2.5 19
vertex 35 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 2.5 19
vertex 33 0 19
vertex 33 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 2.5 6
vertex 35 0 6
vertex 35 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 0 6
vertex 33 2.5 6
vertex 33 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 0 19
vertex 33 2.5 6
vertex 33 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33 2.5 6
vertex 33 0 19
vertex 33 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 0 6
vertex 39 2.5 19
vertex 39 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 2.5 19
vertex 39 0 6
vertex 39 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 0 19
vertex 39 2.5 19
vertex 39 0 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 2.5 19
vertex 37 0 19
vertex 37 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 2.5 6
vertex 39 0 6
vertex 39 2.5 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 39 0 6
vertex 37 2.5 6
vertex 37 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 0 19
vertex 37 2.5 6
vertex 37 2.5 19
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37 2.5 6
vertex 37 0 19
vertex 37 0 6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 31 0
vertex 2.4 33.5 1.8
vertex 2.3 33.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.4 33.5 1.8
vertex 4.2 31 0
vertex 4.3 30.6 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 27.6 0
vertex 1 25.8 3
vertex 3.9 28 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 25.8 3
vertex 3.6 27.6 0
vertex 0.7 25.7 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 27.6 0
vertex 4.3 30.6 1.8
vertex 4.2 31 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 28 3
vertex 4.3 30.6 1.8
vertex 3.6 27.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.3 30.8 1.8
vertex -2.4 33.5 0
vertex -2.3 33.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.4 33.5 0
vertex -4.3 30.8 1.8
vertex -4.2 30.8 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.7 25.7 0
vertex -3.7 27.2 3
vertex 1 25.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 27.2 3
vertex 0.7 25.7 0
vertex -3.3 27 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.3 27 0
vertex -4.3 30.8 1.8
vertex -3.7 27.2 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.3 30.8 1.8
vertex -3.3 27 0
vertex -4.2 30.8 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.3 33.5 0
vertex 1.9 40.5 1.8
vertex 2.2 39.7 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 40.5 1.8
vertex 2.3 33.5 0
vertex 2.4 33.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 33.5 1.8
vertex -2.2 39.6 0
vertex -1.7 40.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.2 39.6 0
vertex -2.3 33.5 1.8
vertex -2.4 33.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 39.7 0
vertex 1.9 40.5 1.8
vertex 1.6 40.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 40.5 1.8
vertex 0.9 41.1 0
vertex 1.6 40.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 40.8 1.8
vertex -0.9 41.1 0
vertex 0 41.2 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.6 40.6 0
vertex -1.7 40.8 1.8
vertex -2.2 39.6 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 41.2 0
vertex 1.9 40.5 1.8
vertex -1.7 40.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 40.5 1.8
vertex 0 41.2 0
vertex 0.9 41.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 40.8 1.8
vertex -1.6 40.6 0
vertex -0.9 41.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.3 30.6 1.8
vertex 4.2 39 3
vertex 3.9 41 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 39 3
vertex 4.3 30.6 1.8
vertex 3.9 28 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.4 33.5 1.8
vertex 3.9 41 1.8
vertex 1.9 40.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 41 1.8
vertex 2.4 33.5 1.8
vertex 4.3 30.6 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 40.5 1.8
vertex 3.9 41 1.8
vertex 1 43.2 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 43.2 1.8
vertex -1.7 40.8 1.8
vertex 1.9 40.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 41.8 1.8
vertex -1.7 40.8 1.8
vertex 1 43.2 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 40.8 1.8
vertex -3.7 41.8 1.8
vertex -2.3 33.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 33.5 1.8
vertex -3.7 41.8 1.8
vertex -4.3 30.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 27.2 3
vertex -3.7 41.8 1.8
vertex -4.2 39 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.7 41.8 1.8
vertex -3.7 27.2 3
vertex -4.3 30.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 41.4 3
vertex 3.9 41 1.8
vertex 4.2 39 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1 43.2 1.8
vertex 3.6 41.4 3
vertex -0.9 43.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.6 41.4 3
vertex 1 43.2 1.8
vertex 3.9 41 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 40.6 3
vertex -3.7 41.8 1.8
vertex -0.9 43.5 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -0.9 43.5 3
vertex -3.7 41.8 1.8
vertex 1 43.2 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 39 3
vertex -3.7 41.8 1.8
vertex -3.9 40.6 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.4 150.2 0
vertex 2.4 153.5 1.8
vertex 2.3 153.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.4 153.5 1.8
vertex 4.4 150.2 0
vertex 4.3 150.6 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.6 146.1 0
vertex 0 145.8 3
vertex 1.6 146.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 145.8 3
vertex 1.6 146.1 0
vertex 0 145.8 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 147 0
vertex 1.6 146.1 3
vertex 3 147 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.6 146.1 3
vertex 3 147 0
vertex 1.6 146.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 147 0
vertex 4.1 148.7 3
vertex 4.4 150.2 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.1 148.7 3
vertex 3 147 0
vertex 3 147 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.1 148.7 3
vertex 4.3 150.6 1.8
vertex 4.4 150.2 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.3 150.8 1.8
vertex -2.4 153.5 0
vertex -2.3 153.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.4 153.5 0
vertex -4.3 150.8 1.8
vertex -4.5 149.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0 145.8 0
vertex -1.6 146.1 3
vertex 0 145.8 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.6 146.1 3
vertex 0 145.8 0
vertex -1.6 146.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 149.1 0
vertex -4.3 150.8 1.8
vertex -3.9 148 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.6 146.1 0
vertex -3.9 148 3
vertex -1.6 146.1 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 148 3
vertex -1.6 146.1 0
vertex -4.5 149.1 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.3 153.5 0
vertex 1.9 160.5 1.8
vertex 1.9 160.4 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 160.5 1.8
vertex 2.3 153.5 0
vertex 2.4 153.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 153.5 1.8
vertex -1.7 160.9 0
vertex -1.7 160.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 160.9 0
vertex -2.3 153.5 1.8
vertex -2.4 153.5 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 160.9 0
vertex 1.9 160.5 1.8
vertex -1.7 160.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 160.5 1.8
vertex -1.7 160.9 0
vertex 1.9 160.4 0
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.3 150.6 1.8
vertex 3.9 161 3
vertex 3.9 161 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 161 3
vertex 4.3 150.6 1.8
vertex 4.1 148.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.4 153.5 1.8
vertex 3.9 161 1.8
vertex 1.9 160.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 161 1.8
vertex 2.4 153.5 1.8
vertex 4.3 150.6 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.9 160.5 1.8
vertex 3.9 161 1.8
vertex 0.2 163.4 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.2 163.4 1.8
vertex -1.7 160.8 1.8
vertex 1.9 160.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 161 1.8
vertex -1.7 160.8 1.8
vertex 0.2 163.4 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1.7 160.8 1.8
vertex -3.9 161 1.8
vertex -2.3 153.5 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.3 153.5 1.8
vertex -3.9 161 1.8
vertex -4.3 150.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 148 3
vertex -3.9 161 1.8
vertex -3.6 161.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.9 161 1.8
vertex -3.9 148 3
vertex -4.3 150.8 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.2 163.4 1.8
vertex 3.9 161 3
vertex 0.7 163.3 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.9 161 3
vertex 0.2 163.4 1.8
vertex 3.9 161 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 0.2 163.4 1.8
vertex 0.7 163.3 3
vertex -3.6 161.7 3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.6 161.7 3
vertex -3.9 161 1.8
vertex 0.2 163.4 1.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.2 23.3
vertex -45.5 39.3 22.7
vertex -45.5 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 39.3 22.7
vertex -48 41.2 23.3
vertex -48 39.6 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.2 23.3
vertex -45.5 41.6 23.8
vertex -48 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.6 23.8
vertex -48 41.2 23.3
vertex -45.5 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 39.6 26.3
vertex -45.5 40.7 26.1
vertex -45.5 40 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.6 23.8
vertex -45.5 41.7 24.5
vertex -48 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.7 24.5
vertex -48 41.6 23.8
vertex -45.5 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 39.3 22.7
vertex -48 38.2 24.4
vertex -45.5 38.5 25.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 38.2 24.4
vertex -45.5 39.3 22.7
vertex -48 39.6 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.6 25.2
vertex -45.5 41.2 25.7
vertex -48 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.2 25.7
vertex -48 41.6 25.2
vertex -45.5 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 39.6 26.3
vertex -45.5 41.2 25.7
vertex -45.5 40.7 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.2 25.7
vertex -48 39.6 26.3
vertex -48 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 41.7 24.5
vertex -45.5 41.6 25.2
vertex -48 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 41.6 25.2
vertex -48 41.7 24.5
vertex -45.5 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 39.6 26.3
vertex -45.5 40 26.2
vertex -45.5 38.5 25.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 39.6 26.3
vertex -45.5 38.5 25.5
vertex -48 38.2 24.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 130.7 22.8
vertex -45.5 131.8 24.9
vertex -48 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 131.8 24.9
vertex -48 130.7 22.8
vertex -45.5 130.7 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.4 23.8
vertex -48 128.3 24.5
vertex -45.5 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.3 24.5
vertex -45.5 128.4 23.8
vertex -48 128.4 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.8 23.3
vertex -48 128.4 23.8
vertex -45.5 128.4 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.4 23.8
vertex -45.5 128.8 23.3
vertex -48 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 129.3 22.9
vertex -45.5 128.8 23.3
vertex -45.5 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.8 23.3
vertex -48 129.3 22.9
vertex -48 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 130.7 22.8
vertex -45.5 129.3 22.9
vertex -45.5 130.7 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 129.3 22.9
vertex -48 130.7 22.8
vertex -48 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 130.4 26.2
vertex -45.5 131.8 24.9
vertex -45.5 130.3 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 131.8 24.9
vertex -48 130.4 26.2
vertex -48 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.3 24.5
vertex -48 128.4 25.2
vertex -45.5 128.4 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.4 25.2
vertex -45.5 128.3 24.5
vertex -48 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.8 25.7
vertex -45.5 129.3 26.1
vertex -45.5 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 129.3 26.1
vertex -48 128.8 25.7
vertex -48 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 129.3 26.1
vertex -45.5 130.3 26.2
vertex -45.5 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 130.3 26.2
vertex -48 129.3 26.1
vertex -48 130.4 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 128.4 25.2
vertex -48 128.8 25.7
vertex -45.5 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -48 128.8 25.7
vertex -45.5 128.4 25.2
vertex -48 128.4 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.2 23.3
vertex 48 39.3 22.7
vertex 48 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 39.3 22.7
vertex 45.5 41.2 23.3
vertex 45.5 39.9 22.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.2 23.3
vertex 48 41.6 23.8
vertex 45.5 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.6 23.8
vertex 45.5 41.2 23.3
vertex 48 41.2 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 40.3 26.2
vertex 45.5 40 26.2
vertex 45.5 40.7 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.6 23.8
vertex 48 41.7 24.5
vertex 45.5 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.7 24.5
vertex 45.5 41.6 23.8
vertex 48 41.6 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 39.3 22.7
vertex 45.5 38.2 24.1
vertex 48 38.5 25.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.6 25.2
vertex 48 41.2 25.7
vertex 45.5 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.2 25.7
vertex 45.5 41.6 25.2
vertex 48 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 39.3 22.7
vertex 45.5 39.9 22.7
vertex 45.5 38.2 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 40.7 26.1
vertex 48 41.2 25.7
vertex 48 40.3 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.2 25.7
vertex 45.5 40.7 26.1
vertex 45.5 41.2 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 41.7 24.5
vertex 48 41.6 25.2
vertex 45.5 41.6 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 41.6 25.2
vertex 45.5 41.7 24.5
vertex 48 41.7 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 39 25.9
vertex 48 40.3 26.2
vertex 48 38.5 25.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 40.3 26.2
vertex 45.5 39 25.9
vertex 45.5 40 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 39 25.9
vertex 48 38.5 25.5
vertex 45.5 38.2 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 130.7 22.8
vertex 48 130.4 22.8
vertex 48 131.8 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 130.7 22.8
vertex 48 131.8 24.1
vertex 45.5 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.4 23.8
vertex 45.5 128.3 24.5
vertex 48 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.3 24.5
vertex 48 128.4 23.8
vertex 45.5 128.4 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.8 23.3
vertex 45.5 128.4 23.8
vertex 48 128.4 23.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.4 23.8
vertex 48 128.8 23.3
vertex 45.5 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 130.7 26.2
vertex 45.5 131.8 24.9
vertex 48 131.8 24.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 129.3 22.9
vertex 48 128.8 23.3
vertex 48 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.8 23.3
vertex 45.5 129.3 22.9
vertex 45.5 128.8 23.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 130.7 22.8
vertex 48 129.3 22.9
vertex 48 130.4 22.8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 129.3 22.9
vertex 45.5 130.7 22.8
vertex 45.5 129.3 22.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 130.7 26.2
vertex 45.5 130.4 26.2
vertex 45.5 131.8 24.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.3 24.5
vertex 45.5 128.4 25.2
vertex 48 128.4 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.4 25.2
vertex 48 128.3 24.5
vertex 45.5 128.3 24.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.8 25.7
vertex 48 129.3 26.1
vertex 48 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 129.3 26.1
vertex 45.5 128.8 25.7
vertex 45.5 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 129.3 26.1
vertex 48 130.7 26.2
vertex 48 129.3 26.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 130.7 26.2
vertex 45.5 129.3 26.1
vertex 45.5 130.4 26.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 48 128.4 25.2
vertex 45.5 128.8 25.7
vertex 48 128.8 25.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 128.8 25.7
vertex 48 128.4 25.2
vertex 45.5 128.4 25.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 0 9.2
vertex -17.3 2.5 13.2
vertex -17.3 2.5 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 2.5 13.2
vertex -17.3 0 9.2
vertex -17.3 0 13.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 2.5 9.2
vertex -17.3 0 9.2
vertex -17.3 2.5 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 0 9.2
vertex -26.7 2.5 9.2
vertex -26.7 0 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 0 13.2
vertex -17.3 2.5 13.2
vertex -17.3 0 13.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.3 2.5 13.2
vertex -26.7 0 13.2
vertex -26.7 2.5 13.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 0 13.2
vertex -26.7 2.5 9.2
vertex -26.7 2.5 13.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -26.7 2.5 9.2
vertex -26.7 0 13.2
vertex -26.7 0 9.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 33.6 31.4
vertex -24 47.6 29.9
vertex -24 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 47.6 29.9
vertex -24 33.6 31.4
vertex -24 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 47.6 29.9
vertex -10 47.6 31.4
vertex -24 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 47.6 31.4
vertex -24 47.6 29.9
vertex -10 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 33.6 29.9
vertex -10 47.6 31.4
vertex -10 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 47.6 31.4
vertex -10 33.6 29.9
vertex -10 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 33.6 29.9
vertex -24 33.6 31.4
vertex -10 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 33.6 31.4
vertex -10 33.6 29.9
vertex -24 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 33.6 31.4
vertex 10 47.6 29.9
vertex 10 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 47.6 29.9
vertex 10 33.6 31.4
vertex 10 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 47.6 29.9
vertex 24 47.6 31.4
vertex 10 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 47.6 31.4
vertex 10 47.6 29.9
vertex 24 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 33.6 29.9
vertex 24 47.6 31.4
vertex 24 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 47.6 31.4
vertex 24 33.6 29.9
vertex 24 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 33.6 29.9
vertex 10 33.6 31.4
vertex 24 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 33.6 31.4
vertex 24 33.6 29.9
vertex 10 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 15.6 31.4
vertex -24 29.6 29.9
vertex -24 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 29.6 29.9
vertex -24 15.6 31.4
vertex -24 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 29.6 29.9
vertex -10 29.6 31.4
vertex -24 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 29.6 31.4
vertex -24 29.6 29.9
vertex -10 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 15.6 29.9
vertex -10 29.6 31.4
vertex -10 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 29.6 31.4
vertex -10 15.6 29.9
vertex -10 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 15.6 29.9
vertex -24 15.6 31.4
vertex -10 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 15.6 31.4
vertex -10 15.6 29.9
vertex -24 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 15.6 31.4
vertex 10 29.6 29.9
vertex 10 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 29.6 29.9
vertex 10 15.6 31.4
vertex 10 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 29.6 29.9
vertex 24 29.6 31.4
vertex 10 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 29.6 31.4
vertex 10 29.6 29.9
vertex 24 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 15.6 29.9
vertex 24 29.6 31.4
vertex 24 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 29.6 31.4
vertex 24 15.6 29.9
vertex 24 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 15.6 29.9
vertex 10 15.6 31.4
vertex 24 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 15.6 31.4
vertex 24 15.6 29.9
vertex 10 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 18.8 31.4
vertex -33.7 18.8 29.9
vertex -33.2 17.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.7 18.8 29.9
vertex -34 18.8 31.4
vertex -35 18.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 17.7 29.9
vertex -35 18.7 31.4
vertex -35.9 17.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 18.7 31.4
vertex -35.9 17.7 29.9
vertex -33.7 18.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 16.3 29.9
vertex -33.2 17.3 31.4
vertex -33.7 18.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 16.3 29.9
vertex -34.4 16.3 31.4
vertex -33.2 17.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 16.3 29.9
vertex -35.9 17.5 31.4
vertex -34.4 16.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 17.5 31.4
vertex -34 16.3 29.9
vertex -35.9 17.7 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.8 46.6 31.4
vertex -33.4 46.1 29.9
vertex -33.3 44.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.8 46.6 31.4
vertex -34.8 46.9 29.9
vertex -33.4 46.1 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.8 46.9 29.9
vertex -35.7 46.4 31.4
vertex -35.8 45.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 44.3 29.9
vertex -35 44.5 31.4
vertex -33.3 44.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 44.3 29.9
vertex -33.3 44.8 31.4
vertex -33.4 46.1 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34.8 46.9 29.9
vertex -33.8 46.6 31.4
vertex -35.7 46.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 44.8 31.4
vertex -35.8 45.3 29.9
vertex -35.7 46.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 44.3 29.9
vertex -35.3 44.8 31.4
vertex -35 44.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 44.8 31.4
vertex -34 44.3 29.9
vertex -35.8 45.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 18.7 29.9
vertex 35.9 17.7 31.4
vertex 33.7 18.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.9 17.7 31.4
vertex 35 18.7 29.9
vertex 35.9 17.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.7 18.8 31.4
vertex 34.5 18.8 29.9
vertex 35 18.7 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.9 17.5 29.9
vertex 34 16.3 31.4
vertex 35.9 17.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 16.3 31.4
vertex 35.9 17.5 29.9
vertex 34.4 16.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.7 18.8 31.4
vertex 33.1 18 29.9
vertex 34.5 18.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 16.3 31.4
vertex 33.1 18 29.9
vertex 33.7 18.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 16.3 31.4
vertex 34.4 16.3 29.9
vertex 33.1 18 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.2 46.9 29.9
vertex 33.4 46.1 31.4
vertex 33.3 44.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.8 46.9 31.4
vertex 35.8 45.9 29.9
vertex 35.8 45.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.8 46.9 31.4
vertex 34.2 46.9 29.9
vertex 35.8 45.9 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.3 44.8 29.9
vertex 35.8 45.3 31.4
vertex 35.8 45.9 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 44.3 31.4
vertex 35 44.5 29.9
vertex 33.3 44.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.2 46.9 29.9
vertex 34.8 46.9 31.4
vertex 33.4 46.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.3 44.8 29.9
vertex 34 44.3 31.4
vertex 35.8 45.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 44.3 31.4
vertex 35.3 44.8 29.9
vertex 35 44.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 44.3 31.4
vertex 33.3 44.8 29.9
vertex 33.4 46.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 14.6 31.4
vertex 37.9 47.4 29.9
vertex 37.6 48.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.9 47.4 29.9
vertex 37.6 14.6 31.4
vertex 37.6 14.7 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.4 13.8 31.4
vertex -37.6 14.6 29.9
vertex -35 13.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 48.9 29.9
vertex -37.6 48.6 31.4
vertex -35 49.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 14.6 29.9
vertex -37.6 48.6 31.4
vertex -37.3 48.9 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 48.6 31.4
vertex -37.6 14.6 29.9
vertex -37.9 15.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.7 49.2 29.9
vertex 35 49.6 31.4
vertex 37.6 48.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 49.6 31.4
vertex 36.7 49.2 29.9
vertex 35 49.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 13.6 29.9
vertex 35 13.6 31.4
vertex -36.4 13.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 13.6 31.4
vertex -35 13.6 29.9
vertex 35 13.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 29.6 31.4
vertex -34 18.8 31.4
vertex -33.2 17.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 33.6 31.4
vertex -33.3 44.8 31.4
vertex -24 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 18.8 31.4
vertex -24 29.6 31.4
vertex -33.3 44.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 44.5 31.4
vertex -34 18.8 31.4
vertex -33.3 44.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 44.5 31.4
vertex -35 18.7 31.4
vertex -34 18.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 44.8 31.4
vertex -35 18.7 31.4
vertex -35 44.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 44.8 31.4
vertex -35.9 17.5 31.4
vertex -35 18.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 48.6 31.4
vertex -35.3 44.8 31.4
vertex -35.7 46.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 44.8 31.4
vertex -37.6 48.6 31.4
vertex -35.9 17.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.9 15.7 31.4
vertex -35.9 17.5 31.4
vertex -37.6 48.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 33.6 31.4
vertex -10 29.6 31.4
vertex -10 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 29.6 31.4
vertex -24 33.6 31.4
vertex -24 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 33.6 31.4
vertex 24 29.6 31.4
vertex 24 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 29.6 31.4
vertex 10 33.6 31.4
vertex 10 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 48.5 31.4
vertex 35.8 45.3 31.4
vertex 37.6 14.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.9 17.7 31.4
vertex 37.6 14.6 31.4
vertex 35.8 45.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 44.3 31.4
vertex 35.9 17.7 31.4
vertex 35.8 45.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 44.3 31.4
vertex 33.7 18.8 31.4
vertex 35.9 17.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 44.3 31.4
vertex 24 33.6 31.4
vertex 33.7 18.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 29.6 31.4
vertex 33.7 18.8 31.4
vertex 24 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 47.6 31.4
vertex 34 44.3 31.4
vertex 33.4 46.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 48.5 31.4
vertex 34.8 46.9 31.4
vertex 35.8 45.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.8 46.9 31.4
vertex 37.6 48.5 31.4
vertex 35 49.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 49.6 31.4
vertex 33.4 46.1 31.4
vertex 34.8 46.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 47.6 31.4
vertex 33.4 46.1 31.4
vertex 35 49.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 44.3 31.4
vertex 24 47.6 31.4
vertex 24 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 49.6 31.4
vertex 10 47.6 31.4
vertex 24 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 33.9 31.4
vertex 10 33.6 31.4
vertex 10 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 33.6 31.4
vertex 2.2 30.1 31.4
vertex 10 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 30.1 31.4
vertex 10 33.6 31.4
vertex 1.5 33.9 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 47.6 31.4
vertex 1.5 33.9 31.4
vertex 10 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 33.9 31.4
vertex -10 47.6 31.4
vertex -2.6 32.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 33.6 31.4
vertex -2.6 32.7 31.4
vertex -10 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 49.6 31.4
vertex -10 47.6 31.4
vertex 10 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 49.6 31.4
vertex -10 47.6 31.4
vertex 35 49.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 47.6 31.4
vertex -33.3 44.8 31.4
vertex -24 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 47.6 31.4
vertex -33.8 46.6 31.4
vertex -33.3 44.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 49.6 31.4
vertex -33.8 46.6 31.4
vertex -24 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 47.6 31.4
vertex -35 49.6 31.4
vertex -24 47.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.8 46.6 31.4
vertex -35 49.6 31.4
vertex -35.7 46.4 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 48.6 31.4
vertex -35.7 46.4 31.4
vertex -35 49.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 16.3 31.4
vertex 37.6 14.6 31.4
vertex 35.9 17.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 14.6 31.4
vertex 34 16.3 31.4
vertex 35 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 15.6 31.4
vertex 33.7 18.8 31.4
vertex 24 29.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.7 18.8 31.4
vertex 24 15.6 31.4
vertex 34 16.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34 16.3 31.4
vertex 24 15.6 31.4
vertex 35 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 15.6 31.4
vertex 35 13.6 31.4
vertex 24 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 29.6 31.4
vertex 2.2 30.1 31.4
vertex 10 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 29.2 31.4
vertex 10 15.6 31.4
vertex 2.2 30.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 29.6 31.4
vertex -2.6 32.7 31.4
vertex -10 33.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.6 32.7 31.4
vertex -10 29.6 31.4
vertex -1 29.2 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 29.2 31.4
vertex -10 29.6 31.4
vertex -10 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 29.2 31.4
vertex -10 15.6 31.4
vertex 10 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 15.6 31.4
vertex 35 13.6 31.4
vertex 10 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.4 13.8 31.4
vertex -10 15.6 31.4
vertex -24 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 29.6 31.4
vertex -33.2 17.3 31.4
vertex -24 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.4 13.8 31.4
vertex -33.2 17.3 31.4
vertex -34.4 16.3 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 15.6 31.4
vertex -36.4 13.8 31.4
vertex 35 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.2 17.3 31.4
vertex -36.4 13.8 31.4
vertex -24 15.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.4 13.8 31.4
vertex -34.4 16.3 31.4
vertex -35.9 17.5 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 17.5 31.4
vertex -37.9 15.7 31.4
vertex -36.4 13.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.9 15.7 31.4
vertex -37.6 14.6 29.9
vertex -36.4 13.8 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 33.6 29.9
vertex -34 44.3 29.9
vertex -33.4 46.1 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 29.6 29.9
vertex -33.7 18.8 29.9
vertex -24 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 44.3 29.9
vertex -24 33.6 29.9
vertex -33.7 18.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 17.7 29.9
vertex -34 44.3 29.9
vertex -33.7 18.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 17.7 29.9
vertex -35.8 45.3 29.9
vertex -34 44.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 17.7 29.9
vertex -37.6 14.6 29.9
vertex -35.8 45.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 48.9 29.9
vertex -35.8 45.3 29.9
vertex -37.6 14.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 29.6 29.9
vertex -10 33.6 29.9
vertex -10 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 33.6 29.9
vertex -24 29.6 29.9
vertex -24 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 29.6 29.9
vertex 24 33.6 29.9
vertex 24 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 33.6 29.9
vertex 10 29.6 29.9
vertex 10 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 14.7 29.9
vertex 35.9 17.5 29.9
vertex 37.9 47.4 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.3 44.8 29.9
vertex 37.9 47.4 29.9
vertex 35.9 17.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.9 47.4 29.9
vertex 35.3 44.8 29.9
vertex 35.8 45.9 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 18.7 29.9
vertex 35.3 44.8 29.9
vertex 35.9 17.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 18.7 29.9
vertex 35 44.5 29.9
vertex 35.3 44.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 18.8 29.9
vertex 35 44.5 29.9
vertex 35 18.7 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 18.8 29.9
vertex 33.3 44.8 29.9
vertex 35 44.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 29.6 29.9
vertex 34.5 18.8 29.9
vertex 33.1 18 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.5 18.8 29.9
vertex 24 29.6 29.9
vertex 33.3 44.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 33.6 29.9
vertex 33.3 44.8 29.9
vertex 24 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.4 16.3 29.9
vertex 37.6 14.7 29.9
vertex 35 13.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 14.7 29.9
vertex 34.4 16.3 29.9
vertex 35.9 17.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 13.6 29.9
vertex 33.1 18 29.9
vertex 34.4 16.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 15.6 29.9
vertex 33.1 18 29.9
vertex 35 13.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 33.1 18 29.9
vertex 24 15.6 29.9
vertex 24 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 13.6 29.9
vertex 10 15.6 29.9
vertex 24 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 29.3 29.9
vertex 10 29.6 29.9
vertex 10 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 29.6 29.9
vertex 2.2 33.1 29.9
vertex 10 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.2 33.1 29.9
vertex 10 29.6 29.9
vertex 1.5 29.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 15.6 29.9
vertex 1.5 29.3 29.9
vertex 10 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 29.3 29.9
vertex -10 15.6 29.9
vertex -2.6 30.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 29.6 29.9
vertex -2.6 30.5 29.9
vertex -10 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 13.6 29.9
vertex -10 15.6 29.9
vertex 10 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 13.6 29.9
vertex -10 15.6 29.9
vertex 35 13.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 15.6 29.9
vertex -33.7 18.8 29.9
vertex -24 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 15.6 29.9
vertex -34 16.3 29.9
vertex -33.7 18.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 13.6 29.9
vertex -34 16.3 29.9
vertex -24 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 15.6 29.9
vertex -35 13.6 29.9
vertex -24 15.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.6 14.6 29.9
vertex -34 16.3 29.9
vertex -35 13.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -34 16.3 29.9
vertex -37.6 14.6 29.9
vertex -35.9 17.7 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.9 47.4 29.9
vertex 35.8 45.9 29.9
vertex 36.7 49.2 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.2 46.9 29.9
vertex 36.7 49.2 29.9
vertex 35.8 45.9 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.7 49.2 29.9
vertex 34.2 46.9 29.9
vertex 35 49.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 47.6 29.9
vertex 34.2 46.9 29.9
vertex 33.3 44.8 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 24 47.6 29.9
vertex 33.3 44.8 29.9
vertex 24 33.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 34.2 46.9 29.9
vertex 24 47.6 29.9
vertex 35 49.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 47.6 29.9
vertex 35 49.6 29.9
vertex 24 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 10 33.6 29.9
vertex 2.2 33.1 29.9
vertex 10 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 34 29.9
vertex 10 47.6 29.9
vertex 2.2 33.1 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 33.6 29.9
vertex -2.6 30.5 29.9
vertex -10 29.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -2.6 30.5 29.9
vertex -10 33.6 29.9
vertex -1 34 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 34 29.9
vertex -10 33.6 29.9
vertex -10 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 34 29.9
vertex -10 47.6 29.9
vertex 10 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 47.6 29.9
vertex 35 49.6 29.9
vertex 10 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 48.9 29.9
vertex -10 47.6 29.9
vertex -24 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -24 33.6 29.9
vertex -33.4 46.1 29.9
vertex -24 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 48.9 29.9
vertex -33.4 46.1 29.9
vertex -34.8 46.9 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -10 47.6 29.9
vertex -37.3 48.9 29.9
vertex 35 49.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -33.4 46.1 29.9
vertex -37.3 48.9 29.9
vertex -24 47.6 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -37.3 48.9 29.9
vertex -34.8 46.9 29.9
vertex -35.8 45.3 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 13.6 29.9
vertex 37.6 14.6 31.4
vertex 35 13.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 37.6 14.6 31.4
vertex 35 13.6 29.9
vertex 37.6 14.7 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.7 49.2 29.9
vertex 37.6 48.5 31.4
vertex 37.9 47.4 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35 49.6 29.9
vertex -35 49.6 31.4
vertex 35 49.6 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35 49.6 31.4
vertex 35 49.6 29.9
vertex -37.3 48.9 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 33.9 31.4
vertex 2.2 33.1 29.9
vertex 2.2 30.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 29.2 31.4
vertex 1.5 29.3 29.9
vertex -2.6 30.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 29.3 29.9
vertex -1 29.2 31.4
vertex 2.2 30.1 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 34 29.9
vertex 1.5 33.9 31.4
vertex -2.6 32.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 33.9 31.4
vertex -1 34 29.9
vertex 2.2 33.1 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 1.5 29.3 29.9
vertex 2.2 30.1 31.4
vertex 2.2 33.1 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 34 29.9
vertex -2.6 32.7 31.4
vertex -2.6 30.5 29.9
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -1 29.2 31.4
vertex -2.6 30.5 29.9
vertex -2.6 32.7 31.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 34.6 42
vertex -28.8 46.6 39
vertex -28.8 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 46.6 39
vertex -28.8 34.6 42
vertex -28.8 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.6 39
vertex -28.8 46.6 39
vertex -28.8 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 46.6 39
vertex -30 34.6 39
vertex -30 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 46.4 43
vertex -30 46.6 43
vertex -30 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 46.6 43
vertex -30 46.4 43
vertex -29.8 47.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.6 43
vertex -30 34.8 43
vertex -30 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 46.6 43
vertex -4 46.4 43
vertex -4 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 34.9 43
vertex -14.4 38.9 43
vertex -5.3 46.2 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 41.7 43
vertex -5.3 46.2 43
vertex -14.4 38.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 34.9 43
vertex -18.1 37.9 43
vertex -14.4 38.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 34.8 43
vertex -18.1 37.9 43
vertex -5.3 34.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 35 43
vertex -19.6 39.5 43
vertex -28.3 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 37.9 43
vertex -28.3 34.8 43
vertex -19.6 39.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 46.2 43
vertex -14.4 41.7 43
vertex -5.7 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -15.4 43 43
vertex -5.7 46.4 43
vertex -14.4 41.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 43.3 43
vertex -5.7 46.4 43
vertex -15.4 43 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 39.5 43
vertex -28.7 35 43
vertex -19.8 41.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 46.3 43
vertex -19.8 41.1 43
vertex -28.7 35 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 43.3 43
vertex -28.7 46.3 43
vertex -5.7 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.8 41.1 43
vertex -28.7 46.3 43
vertex -18.1 43.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.6 39
vertex -30 46.6 43
vertex -30 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 46.6 43
vertex -30 34.6 39
vertex -30 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 46.6 42
vertex -28.8 46.6 39
vertex -30 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 46.6 42
vertex -30 46.6 43
vertex -29.8 47.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 46.6 42
vertex -30 46.6 39
vertex -30 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 46.6 39
vertex -30 46.6 42
vertex -28.8 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.6 39
vertex -30 34.6 42
vertex -30 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 34.6 39
vertex -30 34.6 42
vertex -30 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.6 42
vertex -28.8 34.6 39
vertex -28.8 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 34.6 43
vertex -4 46.6 39
vertex -4 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 46.6 39
vertex -4 34.6 43
vertex -4 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.2 34.6 39
vertex -4 46.6 39
vertex -4 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 46.6 39
vertex -5.2 34.6 39
vertex -5.2 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.2 34.6 39
vertex -4.5 47.2 42
vertex -5.2 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 47.2 42
vertex -5.2 34.6 39
vertex -4.5 33.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 46.6 39
vertex -4 46.6 42
vertex -4 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.2 46.6 39
vertex -4 46.6 42
vertex -4 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 46.6 42
vertex -5.2 46.6 39
vertex -4.5 47.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 33.9 42
vertex -5.2 34.6 39
vertex -4 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 34.6 42
vertex -4 34.6 39
vertex -4 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 34.6 39
vertex -4 34.6 42
vertex -5.2 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.9 47.6 42
vertex -29.8 47.4 45.5
vertex -4.2 47.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 47.4 45.5
vertex -4.9 47.6 42
vertex -29.8 47.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 47.4 45.5
vertex -29.8 47.2 42.1
vertex -30 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.8 43
vertex -29.8 47.4 45.5
vertex -30 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 47.4 45.5
vertex -30 34.8 43
vertex -29.7 33.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.1 33.6 42
vertex -4.2 33.8 45.5
vertex -29.7 33.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 33.8 45.5
vertex -29.1 33.6 42
vertex -4.5 33.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 33.9 42
vertex -4 34.6 43
vertex -4.2 33.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 34.6 43
vertex -4.5 33.9 42
vertex -4 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.7 33.9 45.5
vertex -29.8 34.1 42
vertex -29.1 33.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 47.3 45.5
vertex -4 46.6 43
vertex -4.5 47.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 46.6 43
vertex -4.2 47.3 45.5
vertex -4 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 47.2 42
vertex -4 46.6 43
vertex -4 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.6 43
vertex -29.7 33.9 45.5
vertex -30 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.7 33.9 45.5
vertex -30 34.6 43
vertex -29.8 34.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 34.6 42
vertex -29.8 34.1 42
vertex -30 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 33.8 45.5
vertex -4 46.4 43
vertex -4.2 47.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 46.4 43
vertex -4.2 33.8 45.5
vertex -4 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 47.3 45.5
vertex -13 38 45.4
vertex -4.2 33.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 47.3 45.5
vertex -17 44.2 45.3
vertex -13 38 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17 44.2 45.3
vertex -29.8 47.4 45.5
vertex -21 38 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 47.4 45.5
vertex -17 44.2 45.3
vertex -4.2 47.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -21 38 45.4
vertex -4.2 33.8 45.5
vertex -13 38 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -21 38 45.4
vertex -29.7 33.9 45.5
vertex -4.2 33.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.7 33.9 45.5
vertex -21 38 45.4
vertex -29.8 47.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 47.3 45.5
vertex -4.5 47.2 42
vertex -4.9 47.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 33.9 42
vertex -5.3 35 42
vertex -4.5 47.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 46.3 42
vertex -4.5 47.2 42
vertex -5.3 35 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 47.2 42
vertex -5.3 46.3 42
vertex -4.9 47.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 46.4 42
vertex -4.9 47.6 42
vertex -5.3 46.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 46.4 42
vertex -29.8 47.2 42.1
vertex -4.9 47.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 46.6 42
vertex -28.3 46.4 42
vertex -28.7 46.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 46.6 42
vertex -28.7 46.3 42
vertex -28.8 45.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 33.9 42
vertex -5.7 34.8 42
vertex -5.3 35 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 33.9 42
vertex -28.6 34.9 42
vertex -5.7 34.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.1 33.6 42
vertex -28.6 34.9 42
vertex -4.5 33.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 34.6 42
vertex -28.6 34.9 42
vertex -29.1 33.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.6 34.9 42
vertex -28.8 34.6 42
vertex -28.8 35.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 35.3 42
vertex -28.8 34.6 42
vertex -28.8 45.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 46.6 42
vertex -28.8 45.9 42
vertex -28.8 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 34.1 42
vertex -28.8 34.6 42
vertex -29.1 33.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 34.6 42
vertex -29.8 34.1 42
vertex -30 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 46.4 42
vertex -28.8 46.6 42
vertex -29.8 47.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 47.2 42.1
vertex -28.8 46.6 42
vertex -30 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.6 34.9 42
vertex -28.7 35 43
vertex -28.3 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 35.3 42
vertex -28.7 35 43
vertex -28.6 34.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 35 43
vertex -28.8 45.9 42
vertex -28.7 46.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 45.9 42
vertex -28.7 35 43
vertex -28.8 35.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 46.3 42
vertex -28.7 46.3 43
vertex -28.8 45.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 46.3 43
vertex -28.7 46.3 42
vertex -28.3 46.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 46.4 42
vertex -5.7 46.4 43
vertex -28.7 46.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.7 46.4 43
vertex -28.3 46.4 42
vertex -5.3 46.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 46.3 42
vertex -5.3 46.2 43
vertex -5.7 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 35 42
vertex -5.3 46.2 43
vertex -5.3 46.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 46.2 43
vertex -5.3 35 42
vertex -5.3 34.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 34.9 43
vertex -5.3 35 42
vertex -5.7 34.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.7 34.8 42
vertex -28.3 34.8 43
vertex -5.3 34.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 34.8 43
vertex -5.7 34.8 42
vertex -28.6 34.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 41.7 43
vertex -14.3 41.6 39.2
vertex -15.4 43 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 38.9 43
vertex -14.3 41.6 39.2
vertex -14.4 41.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -15.4 43 43
vertex -14.3 41.6 39.2
vertex -16.3 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.3 41.6 39.2
vertex -14.4 38.9 43
vertex -14.6 39.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.5 39.4 39.2
vertex -19.8 41.1 43
vertex -19.6 41.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.8 41.1 43
vertex -19.5 39.4 39.2
vertex -19.6 39.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 43.3 43
vertex -16.3 43.3 39.2
vertex -18 43.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 39.5 43
vertex -19.5 39.4 39.2
vertex -18.1 37.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 41.4 39.2
vertex -18.1 43.3 43
vertex -18 43.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 43.3 43
vertex -19.6 41.4 39.2
vertex -19.8 41.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 41.4 39.2
vertex -18 43.1 39.2
vertex -17.7 41.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 37.9 39.2
vertex -16.3 39 39.2
vertex -14.6 39.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 37.9 39.2
vertex -19.5 39.4 39.2
vertex -17.7 39.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.3 41.6 39.2
vertex -16.3 41.3 39.2
vertex -16.3 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 43.3 39.2
vertex -18.1 43.3 43
vertex -15.4 43 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 37.9 39.2
vertex -14.4 38.9 43
vertex -18.1 37.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 38.9 43
vertex -17.7 37.9 39.2
vertex -14.6 39.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 37.9 43
vertex -19.5 39.4 39.2
vertex -17.7 37.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 40.8 43
vertex -16.3 40.4 43
vertex -17.2 38.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 40.4 43
vertex -17.7 40.8 43
vertex -16.8 42.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.6 39.2 39.2
vertex -16.3 40.4 43
vertex -14.9 40.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 40.4 43
vertex -14.6 39.2 39.2
vertex -16.3 39 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.6 39.2 39.2
vertex -14.9 40.8 43
vertex -14.3 41.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 41.3 39.2
vertex -14.9 40.8 43
vertex -16.3 40.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.9 40.8 43
vertex -16.3 41.3 39.2
vertex -14.3 41.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 41.3 39.2
vertex -16.8 42.7 43
vertex -16.3 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.8 42.7 43
vertex -16.3 41.3 39.2
vertex -16.3 40.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.8 42.7 43
vertex -18 43.1 39.2
vertex -16.3 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 40.8 43
vertex -18 43.1 39.2
vertex -16.8 42.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18 43.1 39.2
vertex -17.7 40.8 43
vertex -17.7 41.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 41.4 39.2
vertex -17.7 40.8 43
vertex -19.1 40.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 40.8 43
vertex -19.6 41.4 39.2
vertex -17.7 41.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 41.4 39.2
vertex -19.1 40.4 43
vertex -19.5 39.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 39.9 39.2
vertex -19.1 40.4 43
vertex -17.7 40.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.1 40.4 43
vertex -17.7 39.9 39.2
vertex -19.5 39.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.2 38.5 43
vertex -17.7 39.9 39.2
vertex -17.7 40.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 39.9 39.2
vertex -17.2 38.5 43
vertex -17.7 37.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.2 38.5 43
vertex -16.3 39 39.2
vertex -17.7 37.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 40.4 43
vertex -16.3 39 39.2
vertex -17.2 38.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17 44.2 45.3
vertex -21 38 45.4
vertex -13 38 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.6 33.8 42
vertex 5.2 46.6 39
vertex 4.5 47.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 46.6 39
vertex 4.6 33.8 42
vertex 5.2 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.6 39
vertex 5.2 46.6 39
vertex 5.2 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 46.6 39
vertex 4 34.6 39
vertex 4 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.6 43
vertex 4 34.8 43
vertex 4 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 46.6 43
vertex 30 46.4 43
vertex 30 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 34.8 43
vertex 30 34.6 43
vertex 30 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 34.9 43
vertex 19.6 38.9 43
vertex 28.7 46.2 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 41.7 43
vertex 28.7 46.2 43
vertex 19.6 38.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 34.9 43
vertex 15.9 37.9 43
vertex 19.6 38.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 34.8 43
vertex 15.9 37.9 43
vertex 28.7 34.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 35 43
vertex 14.4 39.5 43
vertex 5.7 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 37.9 43
vertex 5.7 34.8 43
vertex 14.4 39.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 46.2 43
vertex 19.6 41.7 43
vertex 28.3 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.6 43 43
vertex 28.3 46.4 43
vertex 19.6 41.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 43.3 43
vertex 28.3 46.4 43
vertex 18.6 43 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 39.5 43
vertex 5.3 35 43
vertex 14.2 41.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 46.3 43
vertex 14.2 41.1 43
vertex 5.3 35 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 43.3 43
vertex 5.3 46.3 43
vertex 28.3 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.2 41.1 43
vertex 5.3 46.3 43
vertex 15.9 43.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.6 39
vertex 4 46.6 43
vertex 4 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 46.6 43
vertex 4 34.6 39
vertex 4 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 47.3 42
vertex 5.2 46.6 39
vertex 4 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 46.6 42
vertex 4 46.6 39
vertex 4 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 46.6 39
vertex 4 46.6 42
vertex 5.2 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.6 39
vertex 4 34.6 42
vertex 4 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 34.6 39
vertex 4 34.6 42
vertex 4 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.6 42
vertex 5.2 34.6 39
vertex 4.6 33.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 34.6 43
vertex 30 46.6 39
vertex 30 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 46.6 39
vertex 30 34.6 43
vertex 30 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 34.6 39
vertex 30 46.6 39
vertex 30 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 46.6 39
vertex 28.8 34.6 39
vertex 28.8 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 34.6 39
vertex 28.8 46.6 42
vertex 28.8 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 46.6 42
vertex 28.8 34.6 39
vertex 28.8 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 46.6 39
vertex 30 46.6 42
vertex 30 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 46.6 39
vertex 30 46.6 42
vertex 30 46.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 46.6 42
vertex 28.8 46.6 39
vertex 28.8 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 34.6 42
vertex 28.8 34.6 39
vertex 30 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 34.6 42
vertex 30 34.6 39
vertex 30 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 34.6 39
vertex 30 34.6 42
vertex 28.8 34.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.1 47.6 42
vertex 4.2 47.4 45.5
vertex 29.7 47.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 47.4 45.5
vertex 29.1 47.6 42
vertex 4.5 47.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 46.6 43
vertex 4.5 47.3 42
vertex 4 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 47.3 42
vertex 4 46.6 43
vertex 4.2 47.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.8 43
vertex 4.2 47.4 45.5
vertex 4 46.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 47.4 45.5
vertex 4 34.8 43
vertex 4.2 33.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.6 33.8 42
vertex 29.8 33.8 45.5
vertex 4.2 33.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 33.8 45.5
vertex 4.6 33.8 42
vertex 29.6 33.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 33.8 45.5
vertex 30 34.6 43
vertex 30 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 33.8 42
vertex 30 34.6 43
vertex 29.8 33.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 34.6 43
vertex 29.6 33.8 42
vertex 30 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 47.3 45.5
vertex 30 46.6 43
vertex 29.8 47.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 46.6 43
vertex 29.7 47.3 45.5
vertex 30 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 47.1 42
vertex 30 46.6 43
vertex 30 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.6 43
vertex 4.2 33.9 45.5
vertex 4 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 33.9 45.5
vertex 4 34.6 43
vertex 4.6 33.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 34.6 42
vertex 4.6 33.8 42
vertex 4 34.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 33.8 45.5
vertex 30 46.4 43
vertex 29.7 47.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 46.4 43
vertex 29.8 33.8 45.5
vertex 30 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 47.3 45.5
vertex 21 43.2 45.4
vertex 29.8 33.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 47.3 45.5
vertex 13 43.2 45.4
vertex 21 43.2 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 43.2 45.4
vertex 29.7 47.3 45.5
vertex 4.2 47.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 37 45.3
vertex 29.8 33.8 45.5
vertex 21 43.2 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17 37 45.3
vertex 4.2 33.9 45.5
vertex 29.8 33.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 33.9 45.5
vertex 13 43.2 45.4
vertex 4.2 47.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13 43.2 45.4
vertex 4.2 33.9 45.5
vertex 17 37 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 47.3 45.5
vertex 29.8 47.1 42
vertex 29.1 47.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 33.8 42
vertex 28.8 34.6 42
vertex 30 34.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 34.8 42
vertex 28.8 34.6 42
vertex 29.6 33.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 46.6 42
vertex 29.8 47.1 42
vertex 30 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 47.1 42
vertex 28.8 46.6 42
vertex 29.1 47.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 34.6 42
vertex 28.8 35.3 42
vertex 28.8 46.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 45.9 42
vertex 28.8 46.6 42
vertex 28.8 35.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.6 46.3 42
vertex 28.8 46.6 42
vertex 28.8 45.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 46.6 42
vertex 28.6 46.3 42
vertex 29.1 47.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 46.4 42
vertex 29.1 47.6 42
vertex 28.6 46.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 46.4 42
vertex 4.5 47.3 42
vertex 29.1 47.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 47.3 42
vertex 5.7 46.4 42
vertex 5.3 46.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 34.6 42
vertex 28.7 34.9 42
vertex 28.8 35.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 34.6 42
vertex 28.3 34.8 42
vertex 28.7 34.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 33.8 42
vertex 5.5 34.8 42
vertex 28.3 34.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.6 33.8 42
vertex 5.5 34.8 42
vertex 29.6 33.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.5 34.8 42
vertex 4.6 33.8 42
vertex 5.2 35.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 35.1 42
vertex 4.6 33.8 42
vertex 5.3 46.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 47.3 42
vertex 5.3 46.2 42
vertex 4.6 33.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.5 34.8 42
vertex 5.3 35 43
vertex 5.7 34.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 35 43
vertex 5.5 34.8 42
vertex 5.2 35.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 35 43
vertex 5.3 46.2 42
vertex 5.3 46.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 46.2 42
vertex 5.3 35 43
vertex 5.2 35.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 46.3 43
vertex 5.3 46.2 42
vertex 5.7 46.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 46.4 42
vertex 28.3 46.4 43
vertex 5.3 46.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 46.4 43
vertex 5.7 46.4 42
vertex 28.6 46.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.6 46.3 42
vertex 28.7 46.2 43
vertex 28.3 46.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 45.9 42
vertex 28.7 46.2 43
vertex 28.6 46.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 35.3 42
vertex 28.7 46.2 43
vertex 28.8 45.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 46.2 43
vertex 28.8 35.3 42
vertex 28.7 34.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 34.9 42
vertex 28.7 34.9 43
vertex 28.8 35.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 34.9 43
vertex 28.7 34.9 42
vertex 28.3 34.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 34.8 42
vertex 5.7 34.8 43
vertex 28.7 34.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 34.8 43
vertex 28.3 34.8 42
vertex 5.5 34.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 41.7 43
vertex 19.7 41.6 39.2
vertex 18.6 43 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 38.9 43
vertex 19.7 41.6 39.2
vertex 19.6 41.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.6 43 43
vertex 19.7 41.6 39.2
vertex 17.7 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.7 41.6 39.2
vertex 19.6 38.9 43
vertex 19.4 39.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.5 39.4 39.2
vertex 14.2 41.1 43
vertex 14.4 41.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.2 41.1 43
vertex 14.5 39.4 39.2
vertex 14.4 39.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 43.3 43
vertex 17.7 43.3 39.2
vertex 16 43.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 39.5 43
vertex 14.5 39.4 39.2
vertex 15.9 37.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 41.4 39.2
vertex 15.9 43.3 43
vertex 16 43.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 43.3 43
vertex 14.4 41.4 39.2
vertex 14.2 41.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 41.4 39.2
vertex 16 43.1 39.2
vertex 16.3 41.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 37.9 39.2
vertex 17.7 39 39.2
vertex 19.4 39.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 37.9 39.2
vertex 14.5 39.4 39.2
vertex 16.3 39.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.7 41.6 39.2
vertex 17.7 41.3 39.2
vertex 17.7 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 43.3 39.2
vertex 15.9 43.3 43
vertex 18.6 43 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 37.9 39.2
vertex 19.6 38.9 43
vertex 15.9 37.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 38.9 43
vertex 16.3 37.9 39.2
vertex 19.4 39.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 37.9 43
vertex 14.5 39.4 39.2
vertex 16.3 37.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 40.8 43
vertex 17.7 40.4 43
vertex 16.8 38.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 40.4 43
vertex 16.3 40.8 43
vertex 17.2 42.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.4 39.2 39.2
vertex 17.7 40.4 43
vertex 19.1 40.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 40.4 43
vertex 19.4 39.2 39.2
vertex 17.7 39 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.4 39.2 39.2
vertex 19.1 40.8 43
vertex 19.7 41.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 41.3 39.2
vertex 19.1 40.8 43
vertex 17.7 40.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.1 40.8 43
vertex 17.7 41.3 39.2
vertex 19.7 41.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 41.3 39.2
vertex 17.2 42.7 43
vertex 17.7 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.2 42.7 43
vertex 17.7 41.3 39.2
vertex 17.7 40.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.2 42.7 43
vertex 16 43.1 39.2
vertex 17.7 43.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 40.8 43
vertex 16 43.1 39.2
vertex 17.2 42.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16 43.1 39.2
vertex 16.3 40.8 43
vertex 16.3 41.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 41.4 39.2
vertex 16.3 40.8 43
vertex 14.9 40.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 40.8 43
vertex 14.4 41.4 39.2
vertex 16.3 41.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 41.4 39.2
vertex 14.9 40.4 43
vertex 14.5 39.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 39.9 39.2
vertex 14.9 40.4 43
vertex 16.3 40.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.9 40.4 43
vertex 16.3 39.9 39.2
vertex 14.5 39.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.8 38.5 43
vertex 16.3 39.9 39.2
vertex 16.3 40.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 39.9 39.2
vertex 16.8 38.5 43
vertex 16.3 37.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.8 38.5 43
vertex 17.7 39 39.2
vertex 16.3 37.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 40.4 43
vertex 17.7 39 39.2
vertex 16.8 38.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 21 43.2 45.4
vertex 13 43.2 45.4
vertex 17 37 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 16.6 42
vertex -28.8 28.6 39
vertex -28.8 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 28.6 39
vertex -28.8 16.6 42
vertex -28.8 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.6 39
vertex -28.8 28.6 39
vertex -28.8 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 28.6 39
vertex -30 16.6 39
vertex -30 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 28.4 43
vertex -30 28.6 43
vertex -30 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 28.6 43
vertex -30 28.4 43
vertex -29.8 29.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.6 43
vertex -30 16.8 43
vertex -30 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 28.6 43
vertex -4 28.4 43
vertex -4 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 16.9 43
vertex -14.4 20.9 43
vertex -5.3 28.2 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 23.7 43
vertex -5.3 28.2 43
vertex -14.4 20.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 16.9 43
vertex -18.1 19.9 43
vertex -14.4 20.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 16.8 43
vertex -18.1 19.9 43
vertex -5.3 16.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 17 43
vertex -19.6 21.5 43
vertex -28.3 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 19.9 43
vertex -28.3 16.8 43
vertex -19.6 21.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 28.2 43
vertex -14.4 23.7 43
vertex -5.7 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -15.4 25 43
vertex -5.7 28.4 43
vertex -14.4 23.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 25.3 43
vertex -5.7 28.4 43
vertex -15.4 25 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 21.5 43
vertex -28.7 17 43
vertex -19.8 23.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 28.3 43
vertex -19.8 23.1 43
vertex -28.7 17 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 25.3 43
vertex -28.7 28.3 43
vertex -5.7 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.8 23.1 43
vertex -28.7 28.3 43
vertex -18.1 25.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.6 39
vertex -30 28.6 43
vertex -30 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 28.6 43
vertex -30 16.6 39
vertex -30 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 28.6 42
vertex -28.8 28.6 39
vertex -30 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 28.6 42
vertex -30 28.6 43
vertex -29.8 29.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 28.6 42
vertex -30 28.6 39
vertex -30 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 28.6 39
vertex -30 28.6 42
vertex -28.8 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.6 39
vertex -30 16.6 42
vertex -30 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 16.6 39
vertex -30 16.6 42
vertex -30 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.6 42
vertex -28.8 16.6 39
vertex -28.8 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 16.6 43
vertex -4 28.6 39
vertex -4 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 28.6 39
vertex -4 16.6 43
vertex -4 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.2 16.6 39
vertex -4 28.6 39
vertex -4 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 28.6 39
vertex -5.2 16.6 39
vertex -5.2 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.2 16.6 39
vertex -4.5 29.2 42
vertex -5.2 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 29.2 42
vertex -5.2 16.6 39
vertex -4.5 15.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 28.6 39
vertex -4 28.6 42
vertex -4 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.2 28.6 39
vertex -4 28.6 42
vertex -4 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 28.6 42
vertex -5.2 28.6 39
vertex -4.5 29.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 15.9 42
vertex -5.2 16.6 39
vertex -4 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 16.6 42
vertex -4 16.6 39
vertex -4 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 16.6 39
vertex -4 16.6 42
vertex -5.2 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.9 29.6 42
vertex -29.8 29.4 45.5
vertex -4.2 29.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 29.4 45.5
vertex -4.9 29.6 42
vertex -29.8 29.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 29.4 45.5
vertex -29.8 29.2 42.1
vertex -30 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.8 43
vertex -29.8 29.4 45.5
vertex -30 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 29.4 45.5
vertex -30 16.8 43
vertex -29.7 15.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.1 15.6 42
vertex -4.2 15.8 45.5
vertex -29.7 15.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 15.8 45.5
vertex -29.1 15.6 42
vertex -4.5 15.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 15.9 42
vertex -4 16.6 43
vertex -4.2 15.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 16.6 43
vertex -4.5 15.9 42
vertex -4 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.7 15.9 45.5
vertex -29.8 16.1 42
vertex -29.1 15.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 29.3 45.5
vertex -4 28.6 43
vertex -4.5 29.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 28.6 43
vertex -4.2 29.3 45.5
vertex -4 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 29.2 42
vertex -4 28.6 43
vertex -4 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.6 43
vertex -29.7 15.9 45.5
vertex -30 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.7 15.9 45.5
vertex -30 16.6 43
vertex -29.8 16.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30 16.6 42
vertex -29.8 16.1 42
vertex -30 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 15.8 45.5
vertex -4 28.4 43
vertex -4.2 29.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4 28.4 43
vertex -4.2 15.8 45.5
vertex -4 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 29.3 45.5
vertex -14 25.6 45.3
vertex -4.2 15.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14 19.6 45.2
vertex -4.2 15.8 45.5
vertex -14 25.6 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 29.3 45.5
vertex -20 25.6 45.2
vertex -14 25.6 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 29.4 45.5
vertex -20 25.6 45.2
vertex -4.2 29.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -20 19.6 45.4
vertex -4.2 15.8 45.5
vertex -14 19.6 45.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -20 19.6 45.4
vertex -29.7 15.9 45.5
vertex -4.2 15.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -20 25.6 45.2
vertex -29.8 29.4 45.5
vertex -20 19.6 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.7 15.9 45.5
vertex -20 19.6 45.4
vertex -29.8 29.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.2 29.3 45.5
vertex -4.5 29.2 42
vertex -4.9 29.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 15.9 42
vertex -5.3 17 42
vertex -4.5 29.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 28.3 42
vertex -4.5 29.2 42
vertex -5.3 17 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 29.2 42
vertex -5.3 28.3 42
vertex -4.9 29.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 28.4 42
vertex -4.9 29.6 42
vertex -5.3 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 28.4 42
vertex -29.8 29.2 42.1
vertex -4.9 29.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 28.6 42
vertex -28.3 28.4 42
vertex -28.7 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 28.6 42
vertex -28.7 28.3 42
vertex -28.8 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 15.9 42
vertex -5.7 16.8 42
vertex -5.3 17 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -4.5 15.9 42
vertex -28.6 16.9 42
vertex -5.7 16.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.1 15.6 42
vertex -28.6 16.9 42
vertex -4.5 15.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 16.6 42
vertex -28.6 16.9 42
vertex -29.1 15.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.6 16.9 42
vertex -28.8 16.6 42
vertex -28.8 17.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 17.3 42
vertex -28.8 16.6 42
vertex -28.8 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 28.6 42
vertex -28.8 27.9 42
vertex -28.8 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 16.1 42
vertex -28.8 16.6 42
vertex -29.1 15.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 16.6 42
vertex -29.8 16.1 42
vertex -30 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 28.4 42
vertex -28.8 28.6 42
vertex -29.8 29.2 42.1
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -29.8 29.2 42.1
vertex -28.8 28.6 42
vertex -30 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.6 16.9 42
vertex -28.7 17 43
vertex -28.3 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 17.3 42
vertex -28.7 17 43
vertex -28.6 16.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 17 43
vertex -28.8 27.9 42
vertex -28.7 28.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.8 27.9 42
vertex -28.7 17 43
vertex -28.8 17.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 28.3 42
vertex -28.7 28.3 43
vertex -28.8 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.7 28.3 43
vertex -28.7 28.3 42
vertex -28.3 28.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 28.4 42
vertex -5.7 28.4 43
vertex -28.7 28.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.7 28.4 43
vertex -28.3 28.4 42
vertex -5.3 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 28.3 42
vertex -5.3 28.2 43
vertex -5.7 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 17 42
vertex -5.3 28.2 43
vertex -5.3 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 28.2 43
vertex -5.3 17 42
vertex -5.3 16.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.3 16.9 43
vertex -5.3 17 42
vertex -5.7 16.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -5.7 16.8 42
vertex -28.3 16.8 43
vertex -5.3 16.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -28.3 16.8 43
vertex -5.7 16.8 42
vertex -28.6 16.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 23.7 43
vertex -14.3 23.6 39.2
vertex -15.4 25 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 20.9 43
vertex -14.3 23.6 39.2
vertex -14.4 23.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -15.4 25 43
vertex -14.3 23.6 39.2
vertex -16.3 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.3 23.6 39.2
vertex -14.4 20.9 43
vertex -14.6 21.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.5 21.4 39.2
vertex -19.8 23.1 43
vertex -19.6 23.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.8 23.1 43
vertex -19.5 21.4 39.2
vertex -19.6 21.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 25.3 43
vertex -16.3 25.3 39.2
vertex -18 25.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 21.5 43
vertex -19.5 21.4 39.2
vertex -18.1 19.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 23.4 39.2
vertex -18.1 25.3 43
vertex -18 25.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 25.3 43
vertex -19.6 23.4 39.2
vertex -19.8 23.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 23.4 39.2
vertex -18 25.1 39.2
vertex -17.7 23.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 19.9 39.2
vertex -16.3 21 39.2
vertex -14.6 21.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 19.9 39.2
vertex -19.5 21.4 39.2
vertex -17.7 21.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.3 23.6 39.2
vertex -16.3 23.3 39.2
vertex -16.3 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 25.3 39.2
vertex -18.1 25.3 43
vertex -15.4 25 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 19.9 39.2
vertex -14.4 20.9 43
vertex -18.1 19.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.4 20.9 43
vertex -17.7 19.9 39.2
vertex -14.6 21.2 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18.1 19.9 43
vertex -19.5 21.4 39.2
vertex -17.7 19.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 22.8 43
vertex -16.3 22.4 43
vertex -17.2 20.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 22.4 43
vertex -17.7 22.8 43
vertex -16.8 24.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.6 21.2 39.2
vertex -16.3 22.4 43
vertex -14.9 22.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 22.4 43
vertex -14.6 21.2 39.2
vertex -16.3 21 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.6 21.2 39.2
vertex -14.9 22.8 43
vertex -14.3 23.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 23.3 39.2
vertex -14.9 22.8 43
vertex -16.3 22.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14.9 22.8 43
vertex -16.3 23.3 39.2
vertex -14.3 23.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 23.3 39.2
vertex -16.8 24.7 43
vertex -16.3 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.8 24.7 43
vertex -16.3 23.3 39.2
vertex -16.3 22.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.8 24.7 43
vertex -18 25.1 39.2
vertex -16.3 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 22.8 43
vertex -18 25.1 39.2
vertex -16.8 24.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -18 25.1 39.2
vertex -17.7 22.8 43
vertex -17.7 23.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 23.4 39.2
vertex -17.7 22.8 43
vertex -19.1 22.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 22.8 43
vertex -19.6 23.4 39.2
vertex -17.7 23.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.6 23.4 39.2
vertex -19.1 22.4 43
vertex -19.5 21.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 21.9 39.2
vertex -19.1 22.4 43
vertex -17.7 22.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -19.1 22.4 43
vertex -17.7 21.9 39.2
vertex -19.5 21.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.2 20.5 43
vertex -17.7 21.9 39.2
vertex -17.7 22.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.7 21.9 39.2
vertex -17.2 20.5 43
vertex -17.7 19.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -17.2 20.5 43
vertex -16.3 21 39.2
vertex -17.7 19.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -16.3 22.4 43
vertex -16.3 21 39.2
vertex -17.2 20.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -20 25.6 45.2
vertex -14 19.6 45.2
vertex -14 25.6 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -14 19.6 45.2
vertex -20 25.6 45.2
vertex -20 19.6 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 16.6 42
vertex 5.2 28.6 39
vertex 4.5 29.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 28.6 39
vertex 5.2 16.6 42
vertex 5.2 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.6 39
vertex 5.2 28.6 39
vertex 5.2 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 28.6 39
vertex 4 16.6 39
vertex 4 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.6 43
vertex 4 16.8 43
vertex 4 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 28.6 43
vertex 30 28.4 43
vertex 30 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 16.8 43
vertex 30 16.6 43
vertex 30 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 16.9 43
vertex 19.6 20.9 43
vertex 28.7 28.2 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 23.7 43
vertex 28.7 28.2 43
vertex 19.6 20.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 16.9 43
vertex 15.9 19.9 43
vertex 19.6 20.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 16.8 43
vertex 15.9 19.9 43
vertex 28.7 16.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 17 43
vertex 14.4 21.5 43
vertex 5.7 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 19.9 43
vertex 5.7 16.8 43
vertex 14.4 21.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 28.2 43
vertex 19.6 23.7 43
vertex 28.3 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.6 25 43
vertex 28.3 28.4 43
vertex 19.6 23.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 25.3 43
vertex 28.3 28.4 43
vertex 18.6 25 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 21.5 43
vertex 5.3 17 43
vertex 14.2 23.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 28.3 43
vertex 14.2 23.1 43
vertex 5.3 17 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 25.3 43
vertex 5.3 28.3 43
vertex 28.3 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.2 23.1 43
vertex 5.3 28.3 43
vertex 15.9 25.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.6 39
vertex 4 28.6 43
vertex 4 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 28.6 43
vertex 4 16.6 39
vertex 4 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 29.3 42
vertex 5.2 28.6 39
vertex 4 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 28.6 42
vertex 4 28.6 39
vertex 4 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 28.6 39
vertex 4 28.6 42
vertex 5.2 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.6 39
vertex 4 16.6 42
vertex 4 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 16.6 39
vertex 4 16.6 42
vertex 4 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.6 42
vertex 5.2 16.6 39
vertex 5.2 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 16.6 43
vertex 30 28.6 39
vertex 30 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 28.6 39
vertex 30 16.6 43
vertex 30 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 16.6 39
vertex 30 28.6 39
vertex 30 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 28.6 39
vertex 28.8 16.6 39
vertex 28.8 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 16.6 39
vertex 28.8 28.6 42
vertex 28.8 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 28.6 42
vertex 28.8 16.6 39
vertex 28.8 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 28.6 39
vertex 30 28.6 42
vertex 30 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 28.6 39
vertex 30 28.6 42
vertex 30 28.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 28.6 42
vertex 28.8 28.6 39
vertex 28.8 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 16.6 42
vertex 28.8 16.6 39
vertex 30 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 16.6 42
vertex 30 16.6 39
vertex 30 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 16.6 39
vertex 30 16.6 42
vertex 28.8 16.6 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.1 29.6 42
vertex 4.2 29.4 45.5
vertex 29.7 29.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 29.4 45.5
vertex 29.1 29.6 42
vertex 4.5 29.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 28.6 43
vertex 4.5 29.3 42
vertex 4 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 29.3 42
vertex 4 28.6 43
vertex 4.2 29.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.8 43
vertex 4.2 29.4 45.5
vertex 4 28.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 29.4 45.5
vertex 4 16.8 43
vertex 4.2 15.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.4 15.8 42
vertex 29.8 15.8 45.5
vertex 4.2 15.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 15.8 45.5
vertex 4.4 15.8 42
vertex 29.6 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 15.8 45.5
vertex 30 16.6 43
vertex 30 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 15.8 42
vertex 30 16.6 43
vertex 29.8 15.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 16.6 43
vertex 29.6 15.8 42
vertex 30 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 29.3 45.5
vertex 30 28.6 43
vertex 29.8 29.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 28.6 43
vertex 29.7 29.3 45.5
vertex 30 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 29.1 42
vertex 30 28.6 43
vertex 30 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.6 43
vertex 4.2 15.9 45.5
vertex 4 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 15.9 45.5
vertex 4 16.6 43
vertex 4.4 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4 16.6 42
vertex 4.4 15.8 42
vertex 4 16.6 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 15.8 45.5
vertex 30 28.4 43
vertex 29.7 29.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30 28.4 43
vertex 29.8 15.8 45.5
vertex 30 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 20.7 45.5
vertex 18.6 19.6 45.3
vertex 19.8 21.7 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 20.7 45.5
vertex 15.4 19.6 45.2
vertex 18.6 19.6 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.4 19.6 45.2
vertex 15 20.7 45.5
vertex 15.5 18.3 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 29.3 45.5
vertex 19.8 21.7 45.5
vertex 29.8 15.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 29.3 45.5
vertex 19.7 25.4 45.5
vertex 19.8 21.7 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 29.3 45.5
vertex 17.5 26.8 45.5
vertex 19.7 25.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 29.4 45.5
vertex 17.5 26.8 45.5
vertex 29.7 29.3 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.5 26.8 45.5
vertex 4.2 29.4 45.5
vertex 14.2 25.5 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.3 17.8 45.5
vertex 19.8 21.7 45.5
vertex 18.6 19.6 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.8 21.7 45.5
vertex 18.3 17.8 45.5
vertex 29.8 15.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.8 17 45.3
vertex 29.8 15.8 45.5
vertex 18.3 17.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 20.7 45.5
vertex 4.2 15.9 45.5
vertex 15.5 18.3 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.2 15.9 45.5
vertex 14.2 25.5 45.5
vertex 4.2 29.4 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.8 17 45.3
vertex 4.2 15.9 45.5
vertex 29.8 15.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.2 25.5 45.5
vertex 4.2 15.9 45.5
vertex 15 20.7 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.5 18.3 45.4
vertex 4.2 15.9 45.5
vertex 15.8 17 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.5 25.1 45.5
vertex 16.1 21.5 45.5
vertex 19 22.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.2 25.6 45.5
vertex 16.1 21.5 45.5
vertex 18.5 25.1 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 23.9 45.5
vertex 16.1 21.5 45.5
vertex 16.2 25.6 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.7 29.3 45.5
vertex 29.8 29.1 42
vertex 29.1 29.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 15.8 42
vertex 28.8 16.6 42
vertex 30 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 16.8 42
vertex 28.8 16.6 42
vertex 29.6 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 28.6 42
vertex 29.8 29.1 42
vertex 30 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.8 29.1 42
vertex 28.8 28.6 42
vertex 29.1 29.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 16.6 42
vertex 28.8 17.3 42
vertex 28.8 28.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 27.9 42
vertex 28.8 28.6 42
vertex 28.8 17.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.6 28.3 42
vertex 28.8 28.6 42
vertex 28.8 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 28.6 42
vertex 28.6 28.3 42
vertex 29.1 29.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 28.4 42
vertex 29.1 29.6 42
vertex 28.6 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 28.4 42
vertex 4.5 29.3 42
vertex 29.1 29.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 29.3 42
vertex 5.7 28.4 42
vertex 5.3 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 29.3 42
vertex 5.3 28.3 42
vertex 5.2 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 16.6 42
vertex 28.7 16.9 42
vertex 28.8 17.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 16.6 42
vertex 28.3 16.8 42
vertex 28.7 16.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 29.6 15.8 42
vertex 5.5 16.8 42
vertex 28.3 16.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.4 15.8 42
vertex 5.5 16.8 42
vertex 29.6 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 16.6 42
vertex 5.5 16.8 42
vertex 4.4 15.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.5 16.8 42
vertex 5.2 16.6 42
vertex 5.2 17.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 17.1 42
vertex 5.2 16.6 42
vertex 5.2 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 4.5 29.3 42
vertex 5.2 27.9 42
vertex 5.2 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 16.6 42
vertex 4.4 15.8 42
vertex 4 16.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.5 16.8 42
vertex 5.3 17 43
vertex 5.7 16.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 17 43
vertex 5.5 16.8 42
vertex 5.2 17.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 17 43
vertex 5.2 27.9 42
vertex 5.3 28.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.2 27.9 42
vertex 5.3 17 43
vertex 5.2 17.1 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 28.3 42
vertex 5.3 28.3 43
vertex 5.2 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.3 28.3 43
vertex 5.3 28.3 42
vertex 5.7 28.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 28.4 42
vertex 28.3 28.4 43
vertex 5.3 28.3 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 28.4 43
vertex 5.7 28.4 42
vertex 28.6 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.6 28.3 42
vertex 28.7 28.2 43
vertex 28.3 28.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 27.9 42
vertex 28.7 28.2 43
vertex 28.6 28.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.8 17.3 42
vertex 28.7 28.2 43
vertex 28.8 27.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 28.2 43
vertex 28.8 17.3 42
vertex 28.7 16.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 16.9 42
vertex 28.7 16.9 43
vertex 28.8 17.3 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.7 16.9 43
vertex 28.7 16.9 42
vertex 28.3 16.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 28.3 16.8 42
vertex 5.7 16.8 43
vertex 28.7 16.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 5.7 16.8 43
vertex 28.3 16.8 42
vertex 5.5 16.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 23.7 43
vertex 19.7 23.6 39.2
vertex 18.6 25 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 20.9 43
vertex 19.7 23.6 39.2
vertex 19.6 23.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.6 25 43
vertex 19.7 23.6 39.2
vertex 17.7 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.7 23.6 39.2
vertex 19.6 20.9 43
vertex 19 20.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.5 21.4 39.2
vertex 14.2 23.1 43
vertex 14.4 23.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.2 23.1 43
vertex 14.5 21.4 39.2
vertex 14.4 21.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 25.3 43
vertex 17.7 25.3 39.2
vertex 16 25.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 21.5 43
vertex 14.5 21.4 39.2
vertex 15.9 19.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 23.4 39.2
vertex 15.9 25.3 43
vertex 16 25.1 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 25.3 43
vertex 14.4 23.4 39.2
vertex 14.2 23.1 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 23.4 39.2
vertex 16 25.1 39.2
vertex 16.3 23.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 19.9 39.2
vertex 17.7 21 39.2
vertex 19 20.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 19.9 39.2
vertex 14.5 21.4 39.2
vertex 16.3 21.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.1 21.9 39.2
vertex 19.7 23.6 39.2
vertex 19 20.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 20.6 39.2
vertex 17.7 21 39.2
vertex 19.1 21.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.7 23.6 39.2
vertex 17.7 23.3 39.2
vertex 17.7 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 25.3 39.2
vertex 15.9 25.3 43
vertex 18.6 25 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 19.9 39.2
vertex 19.6 20.9 43
vertex 15.9 19.9 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.6 20.9 43
vertex 16.3 19.9 39.2
vertex 19 20.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.9 19.9 43
vertex 14.5 21.4 39.2
vertex 16.3 19.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 22.8 43
vertex 17.7 22.4 43
vertex 16.8 20.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 22.4 43
vertex 16.3 22.8 43
vertex 17.2 24.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.1 21.9 39.2
vertex 17.7 22.4 43
vertex 19.1 22.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 22.4 43
vertex 19.1 21.9 39.2
vertex 17.7 21 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.1 21.9 39.2
vertex 19.1 22.8 43
vertex 19.7 23.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 23.3 39.2
vertex 19.1 22.8 43
vertex 17.7 22.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.1 22.8 43
vertex 17.7 23.3 39.2
vertex 19.7 23.6 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 23.3 39.2
vertex 17.2 24.7 43
vertex 17.7 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.2 24.7 43
vertex 17.7 23.3 39.2
vertex 17.7 22.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.2 24.7 43
vertex 16 25.1 39.2
vertex 17.7 25.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 22.8 43
vertex 16 25.1 39.2
vertex 17.2 24.7 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16 25.1 39.2
vertex 16.3 22.8 43
vertex 16.3 23.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 23.4 39.2
vertex 16.3 22.8 43
vertex 14.9 22.4 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 22.8 43
vertex 14.4 23.4 39.2
vertex 16.3 23.3 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.4 23.4 39.2
vertex 14.9 22.4 43
vertex 14.5 21.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 21.9 39.2
vertex 14.9 22.4 43
vertex 16.3 22.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.9 22.4 43
vertex 16.3 21.9 39.2
vertex 14.5 21.4 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.8 20.5 43
vertex 16.3 21.9 39.2
vertex 16.3 22.8 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.3 21.9 39.2
vertex 16.8 20.5 43
vertex 16.3 19.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.8 20.5 43
vertex 17.7 21 39.2
vertex 16.3 19.9 39.2
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.7 22.4 43
vertex 17.7 21 39.2
vertex 16.8 20.5 43
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.8 25.5 44.7
vertex 18.8 22.4 44.7
vertex 19.7 21.8 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.8 25.5 44.7
vertex 18.2 25.4 44.7
vertex 18.8 22.4 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 26.7 44.7
vertex 18.2 25.4 44.7
vertex 19.8 25.5 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 26.7 44.7
vertex 14.9 24.5 44.7
vertex 18.2 25.4 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13.8 24.1 44.7
vertex 14.9 24.5 44.7
vertex 15.7 26.7 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.8 22.4 44.7
vertex 17.5 20.4 44.7
vertex 19.7 21.8 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.2 21.6 44.7
vertex 17.5 20.4 44.7
vertex 18.8 22.4 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.2 21.6 44.7
vertex 14.7 21.3 44.7
vertex 17.5 20.4 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.7 21.3 44.7
vertex 16.2 21.6 44.7
vertex 14.9 24.5 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 14.9 24.5 44.7
vertex 13.8 24.1 44.7
vertex 14.7 21.3 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.4 19.6 45.2
vertex 18.6 18.4 44.7
vertex 18.6 19.6 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.6 18.4 44.7
vertex 15.4 19.6 45.2
vertex 15.5 18.3 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.2 17.3 44.7
vertex 15.8 17.9 44.7
vertex 15.8 17 45.3
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.8 21.7 45.5
vertex 19.7 21.8 44.7
vertex 17.5 20.4 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.7 21.8 44.7
vertex 19.8 21.7 45.5
vertex 19.8 25.5 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.7 25.4 45.5
vertex 19.8 25.5 44.7
vertex 19.8 21.7 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19.8 25.5 44.7
vertex 19.7 25.4 45.5
vertex 17.5 26.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.5 26.8 45.5
vertex 15.7 26.7 44.7
vertex 19.8 25.5 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 26.7 44.7
vertex 17.5 26.8 45.5
vertex 14.2 25.5 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.7 26.7 44.7
vertex 14.2 25.5 45.5
vertex 13.8 24.1 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 20.7 45.5
vertex 13.8 24.1 44.7
vertex 14.2 25.5 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 13.8 24.1 44.7
vertex 15 20.7 45.5
vertex 14.7 21.3 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 20.7 45.5
vertex 17.5 20.4 44.7
vertex 14.7 21.3 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 17.5 20.4 44.7
vertex 15 20.7 45.5
vertex 19.8 21.7 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.2 21.6 44.7
vertex 16.1 21.5 45.5
vertex 14.9 24.5 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15 23.9 45.5
vertex 14.9 24.5 44.7
vertex 16.1 21.5 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.2 25.6 45.5
vertex 14.9 24.5 44.7
vertex 15 23.9 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.2 25.6 45.5
vertex 18.2 25.4 44.7
vertex 14.9 24.5 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.2 25.4 44.7
vertex 16.2 25.6 45.5
vertex 18.5 25.1 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 19 22.8 45.5
vertex 18.2 25.4 44.7
vertex 18.5 25.1 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.2 25.4 44.7
vertex 19 22.8 45.5
vertex 18.8 22.4 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.8 22.4 44.7
vertex 19 22.8 45.5
vertex 16.1 21.5 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 16.1 21.5 45.5
vertex 16.2 21.6 44.7
vertex 18.8 22.4 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.6 18.4 44.7
vertex 15.5 18.3 45.4
vertex 18.3 17.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.6 19.6 45.3
vertex 18.6 18.4 44.7
vertex 18.3 17.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.8 17.9 44.7
vertex 18.3 17.8 45.5
vertex 15.5 18.3 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.3 17.8 45.5
vertex 15.8 17.9 44.7
vertex 18.2 17.3 44.7
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 15.8 17 45.3
vertex 15.8 17.9 44.7
vertex 15.5 18.3 45.4
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 18.2 17.3 44.7
vertex 15.8 17 45.3
vertex 18.3 17.8 45.5
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 4.4 40
vertex 36.2 12.8 40
vertex 45.8 165.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 160 40
vertex 45.8 165.8 40
vertex 36.2 12.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 4.4 40
vertex 43 2.4 40
vertex 35.9 12.1 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 169.8 40
vertex 45.8 165.8 40
vertex 36 160 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 4.4 40
vertex 35.9 12.1 40
vertex 36.2 12.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43 2.4 40
vertex 35.2 11.8 40
vertex 35.9 12.1 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43 2.4 40
vertex -36 12 40
vertex 35.2 11.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 6.2 40
vertex -36 12 40
vertex -41.8 2.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 2.2 40
vertex -36 12 40
vertex 43 2.4 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.8 165.8 40
vertex 41.8 169.8 40
vertex 44.8 168.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 160.2 40
vertex 41.8 169.8 40
vertex 36 160 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 160.2 40
vertex -43 169.6 40
vertex 41.8 169.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 159.9 40
vertex -43 169.6 40
vertex -35.2 160.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 167.6 40
vertex -35.9 159.9 40
vertex -36.2 159.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 12 40
vertex -45.8 6.2 40
vertex -36.2 159.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 6.2 40
vertex -41.8 2.2 40
vertex -44.8 3.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 167.6 40
vertex -36.2 159.2 40
vertex -45.8 6.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 159.9 40
vertex -45.5 167.6 40
vertex -43 169.6 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 167.6 42
vertex 36.2 159.2 42
vertex 45.8 6.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 12 42
vertex 45.8 6.2 42
vertex 36.2 159.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 167.6 42
vertex 43 169.6 42
vertex 35.9 159.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 2.2 42
vertex 45.8 6.2 42
vertex 36 12 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.5 167.6 42
vertex 35.9 159.9 42
vertex 36.2 159.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43 169.6 42
vertex 35.2 160.2 42
vertex 35.9 159.9 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43 169.6 42
vertex -36 160 42
vertex 35.2 160.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 165.8 42
vertex -36 160 42
vertex -41.8 169.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 169.8 42
vertex -36 160 42
vertex 43 169.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.8 6.2 42
vertex 41.8 2.2 42
vertex 44.8 3.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 11.8 42
vertex 41.8 2.2 42
vertex 36 12 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 11.8 42
vertex -43 2.4 42
vertex 41.8 2.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 12.1 42
vertex -43 2.4 42
vertex -35.2 11.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 4.4 42
vertex -35.9 12.1 42
vertex -36.2 12.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 160 42
vertex -45.8 165.8 42
vertex -36.2 12.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 165.8 42
vertex -41.8 169.8 42
vertex -44.8 168.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.5 4.4 42
vertex -36.2 12.8 42
vertex -45.8 165.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 12.1 42
vertex -45.5 4.4 42
vertex -43 2.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.8 3.2 42
vertex 43 2.4 40
vertex 45.5 4.4 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.8 3.2 42
vertex 45.5 4.4 40
vertex 45.8 6.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.8 6.2 42
vertex 45.8 165.8 40
vertex 45.5 167.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 45.8 165.8 40
vertex 45.8 6.2 42
vertex 45.5 4.4 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.8 168.8 40
vertex 45.5 167.6 42
vertex 45.8 165.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 44.8 168.8 40
vertex 43 169.6 42
vertex 45.5 167.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43 169.6 42
vertex 44.8 168.8 40
vertex 41.8 169.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 169.8 40
vertex -41.8 169.8 42
vertex 43 169.6 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 169.8 42
vertex 41.8 169.8 40
vertex -43 169.6 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43 169.6 40
vertex -44.8 168.8 42
vertex -41.8 169.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.8 168.8 42
vertex -43 169.6 40
vertex -45.5 167.6 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.8 168.8 42
vertex -45.5 167.6 40
vertex -45.8 165.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 6.2 40
vertex -45.8 165.8 42
vertex -45.5 167.6 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -45.8 165.8 42
vertex -45.8 6.2 40
vertex -45.5 4.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.8 3.2 40
vertex -45.5 4.4 42
vertex -45.8 6.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -44.8 3.2 40
vertex -43 2.4 42
vertex -45.5 4.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -43 2.4 42
vertex -44.8 3.2 40
vertex -41.8 2.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -41.8 2.2 40
vertex 41.8 2.2 42
vertex -43 2.4 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 41.8 2.2 42
vertex -41.8 2.2 40
vertex 43 2.4 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 43 2.4 40
vertex 44.8 3.2 42
vertex 41.8 2.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 12 40
vertex -35.9 12.1 42
vertex -35.2 11.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 12.1 42
vertex -36 12 40
vertex -36.2 12.8 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.2 12.8 42
vertex -36.2 159.2 40
vertex -36 160 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36.2 159.2 40
vertex -36.2 12.8 42
vertex -36 12 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.9 159.9 40
vertex -36 160 42
vertex -36.2 159.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -36 160 42
vertex -35.9 159.9 40
vertex -35.2 160.2 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 160.2 40
vertex 35.2 160.2 42
vertex -36 160 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.2 160.2 42
vertex -35.2 160.2 40
vertex 36 160 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 160 40
vertex 35.9 159.9 42
vertex 35.2 160.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.9 159.9 42
vertex 36 160 40
vertex 36.2 159.2 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.2 12.8 40
vertex 36.2 159.2 42
vertex 36 160 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36.2 159.2 42
vertex 36.2 12.8 40
vertex 36 12 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.9 12.1 40
vertex 36 12 42
vertex 36.2 12.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 36 12 42
vertex 35.9 12.1 40
vertex 35.2 11.8 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 35.2 11.8 40
vertex -35.2 11.8 42
vertex 36 12 42
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.2 11.8 42
vertex 35.2 11.8 40
vertex -36 12 40
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.9 49.5 39
vertex 30.9 157.5 33
vertex 30.9 157.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.9 157.5 33
vertex 30.9 49.5 39
vertex 30.8 49.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 49.6 33
vertex 30.9 157.5 33
vertex 30.8 49.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 49.6 33
vertex 3.5 49.6 33
vertex 3 49.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 49.6 33
vertex 3 49.5 33
vertex -3 49.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3.5 49.6 33
vertex -3.5 49.6 33
vertex 30.9 157.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.9 157.5 33
vertex -3.5 49.6 33
vertex -30.8 49.6 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3.5 49.6 33
vertex -30.9 157.5 33
vertex 30.9 157.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.8 49.6 33
vertex -30.9 157.5 39
vertex -30.9 157.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.9 157.5 39
vertex -30.8 49.6 33
vertex -30.9 49.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 30.9 157.5 33
vertex -30.9 157.5 39
vertex 30.9 157.5 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -30.9 157.5 39
vertex 30.9 157.5 33
vertex -30.9 157.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -3 49.5 33
vertex 2.3 49.3 39
vertex -2.3 49.3 39
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 2.3 49.3 39
vertex -3 49.5 33
vertex 3 49.5 33
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 114 9.6
vertex 42 103.5 8
vertex 42 114 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 4 9.6
vertex 42 103.5 8
vertex 42 114 9.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 103.5 8
vertex 42 4 9.6
vertex 42 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 114 9.6
vertex 42 4 9.6
vertex 42 114 9.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 4 9.6
vertex -38 114 9.6
vertex -38 4 9.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 7.5 8
vertex -38 114 9.6
vertex -38 114 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 4 9.6
vertex -38 7.5 8
vertex -37.2 4.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 7.5 8
vertex -38 4 9.6
vertex -38 114 9.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 114 8
vertex -38 114 9.6
vertex 42 114 9.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 114 9.6
vertex 42 114 8
vertex -38 114 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -35.3 4 8
vertex -38 4 9.6
vertex -37.2 4.8 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 3 4 8
vertex -38 4 9.6
vertex -35.3 4 8
endloop
endfacet
facet normal 0 0 0
outer loop
vertex -38 4 9.6
vertex 3 4 8
vertex 42 4 9.6
endloop
endfacet
facet normal 0 0 0
outer loop
vertex 42 4 9.6
vertex 3 4 8
vertex 42 4 8
endloop
endfacet
endsolid bedienteil
```

<sub>Vereinfachte Vorschau aus `gehaeuse/garage-gehaeuse.scad` (96 × 172 × 42 mm). Die einzelnen Druckteile in voller Auflösung liegen in [`gehaeuse/`](gehaeuse/) – ein Klick auf eine STL-Datei öffnet sie ebenfalls im 3D-Viewer.</sub>

Quellen der Simulation: [`3d-modell/`](3d-modell/) – [beleuchtet](https://phil-schneider.github.io/garage-controller/bedienteil-beleuchtet.html) · [unbeleuchtet](https://phil-schneider.github.io/garage-controller/bedienteil-unbeleuchtet.html)

## 🌐 Weboberfläche

### [▶ Demo ausprobieren](https://phil-schneider.github.io/garage-controller/webseite/)

Der Controller hat eine eigene Webseite (`http://garage-controller.local`), die komplett auf dem ESP läuft. Die Demo zeigt genau diese Seite mit Beispielwerten – unten die Knöpfe **Einparken**, **Hindernis** und **Laser-Fehler** spielen die Situationen durch.

- **Steuerung:** wie das Display – Torstatus, Klima, Auto, Lichtschranke, Tasten **Tor** und **Licht**. Beim Einparken grosse Abstandsanzeige (grün → gelb → rot → STOP), bei einem Hindernis roter Vollbild-Hinweis.
- **Einstellungen:** alles, was sonst in Home Assistant einstellbar ist, plus Lichter mit Farbe und Effekt, **Simulation**, Einstellungen sichern/laden und **Firmware-Update** im Browser.
- **Info:** installierte und neueste Firmware-Version, Zustand aller Bauteile, Build-Zeit, IP, lokaler Name, WLAN, Speicher, Live-Log.

Quelle: [`firmware/garage-web.js`](firmware/garage-web.js) – wird per `js_include` in die Firmware eingebettet. Die Demo baut der Workflow bei jeder Änderung neu.

## 📁 Aufbau des Repos

```
├── firmware/      ESPHome-Konfiguration (garage-controller.yaml) + Weboberfläche (garage-web.js)
├── pcb/           Hauptplatine 110 × 80 mm (mit den 4 Taster-LEDs): KiCad, Gerber-ZIP, JLCPCB-BOM/CPL, Stückliste, Vorschau
│   └── scripts/   Generator, Autorouting (Freerouting) und Fertigungsdaten
├── gehaeuse/      OpenSCAD-Quelle, druckfertige STL-Dateien, Bambu-Studio-Projekt (P2S), Druckanleitung
├── 3d-modell/     Interaktive Simulation (HTML / three.js) + STL-Vorschau
├── docs/          Ausführliche Anleitung und Planungsnotizen
└── archiv/        v1.0 (OLED statt Touch-Display), v1.1-tasterplatine (entfallen, nur Referenz)
```

## 🚀 Schnellstart

**1. Platine bestellen (JLCPCB)**
- Nur noch **eine Platine** (ab v1.2): `pcb/garage-controller-v1.2-gerber.zip` – 2 Lagen, 1,6 mm, Bestückung **Top / Standard** mit `pcb/JLCPCB_BOM.csv` + `pcb/JLCPCB_CPL.csv`. Die Tasterplatine entfällt, die Taster-LEDs sind mit drauf.
- PCBA **Standard** (ESP32-Modul und WS2812B-2020 sind bei JLC „Standard Only“). LCSC-Nummern geprüft (01.12.2026, WS2812B-2020-V6 C52917434 am 08.12.2026 – C965555 nicht mehr lieferbar). Drehung der 4 Taster-LEDs D10–D13 am 08.12.2026 in der JLC-Bestückungsvorschau geprüft: passt mit 0° (DO oben links, GND unten links, DI unten rechts, VDD oben rechts). THT-Teile (Relais, Klemmen, JST) und die MX-Schalter selbst löten – siehe `pcb/Stueckliste_komplett.csv`.

**2. Gehäuse drucken** – Anleitung: **[gehaeuse/DRUCKEN.md](gehaeuse/DRUCKEN.md)**
- Bambu Lab (P2S, mit AMS): [`gehaeuse/garage-gehaeuse-P2S-v3.3mf`](gehaeuse/garage-gehaeuse-P2S-v3.3mf) in Bambu Studio öffnen – 5 Platten, Filamente zugeordnet, Tastenkappen mit eingelegten Symbolen.
- Andere Drucker: STL-Dateien aus [`gehaeuse/`](gehaeuse/). PETG (Gehäuse) und PETG transluzent (Diffusor, Kappen), keine Stützen.
- Zuerst das Testteil drucken (Platte 1): prüft MX-Schalter, Tastenführung, Gewindeeinsätze, Kabelverschraubung und Antennenbuchse. Display-Modul nachmessen.

**3. Firmware flashen**
- In Home Assistant → ESPHome → neues Gerät → Inhalt von `firmware/garage-controller.yaml` einfügen.
- `firmware/garage-web.js` daneben legen (eigene Webseite).
- In `secrets.yaml`: `wifi_ssid`, `wifi_password`, `ap_password`, `api_key`, `web_username`, `web_password` (Vorlage: `firmware/secrets.example.yaml`).
- Erstes Flashen per USB-C („Factory format“), danach über ESPHome oder im Browser („OTA format“).
- Zuerst **Simulation** einschalten und die Abläufe durchspielen, erst danach den Antrieb anschliessen.

**4. Anschliessen**
- J1 = 12 V, J4 → Chamberlain Klemme 1 + 2, J6 ← Klemme 6 + 7 (Blinklicht).
- WLAN-Antenne: Pigtail auf den U.FL-Stecker von U1, RP-SMA-Buchse in die Bohrung links oben am Gehäuse, Antenne aufschrauben. Sendeleistung `wifi_power` in der Firmware passt für 2–3 dBi.
- Externe Komponenten und Kabeltypen: **[Kabelanschlüsse](#-kabelanschlüsse)**
- Alle Anschlüsse, Pinbelegung und Einstellungen: **[docs/ANLEITUNG.md](docs/ANLEITUNG.md)**

## 🔌 Kabelanschlüsse

Alle Komponenten, die **ausserhalb des Gehäuses** sitzen. Im Gehäuse verbaut sind Display, Taster, Gehäuse-LED-Band, Radar LD2410C, SHT40 und BH1750. Die WLAN-Antenne wird direkt aufs Gehäuse geschraubt (RP-SMA).

Es kommen bis zu **6 Kabel** aus dem Gehäuse: 5 oben, die alle im selben Kabelkanal zur Decke laufen, und 1 unten zur Lichtschranke. Jedes Kabel hat eine eigene M12-Kabelverschraubung. Das I²C-Kabel zum VL53L1X darf höchstens ca. 3 m lang sein. Ohne VL53L1X die fünfte Öffnung mit einer Verschraubung und einem kurzen Kabelrest oder Blindstopfen schliessen.

| Komponente | Montageort | Anschluss an der Komponente | Anschluss Platine | Kabel (Empfehlung) | Durchführung | Länge ca. |
|---|---|---|---|---|---|---|
| **TF-Luna ②** Einparkhilfe + Auto-Erkennung | Regalmitte an der Rückwand, ca. 55 cm hoch | Stecker 1,25 mm, 6-polig (Kabel liegt meist bei), Pin 5 + 6 frei | **J8** JST-XH 4 (Aufdruck „TF-LUNA“) | **Netzwerk-Patchkabel** (Litze, Ø ≤ 5,8 mm), 5 V und GND doppelt | oben, 1. von links | ca. 10 m, mit Reserve 12 m |
| **Netzteil 12 V**, ≥ 5 A | Steckdose beim Motor (Decke) | je nach Netzteil: Hohlstecker (mit Adapter auf Schraubklemmen) oder Schraubklemmen | **J1** Schraubklemme: 1 = +12 V, 2 = GND | **2 × 0,82 mm² CCA, doppelt verlegt** (oder 1 × 2 × 1,5 mm² Kupfer) | oben, 2. von links | ca. 6 m |
| **Chamberlain ML1000EV** – Impuls + Blinklicht, dazu **2 Reedkontakte** | Motorkopf (Klemme 1 + 2, 6 + 7), Reedkontakte an der Laufschiene | Schraubklemmen am Antrieb; Reedkontakte mit 2-adrigem Kabelschwanz | **J4**, **J6** (Schraubklemmen), **J13** JST-XH 4 (Pin 4 frei) | **ein Cat-Kabel** (Patchkabel, 7 von 8 Adern belegt) | oben, 3. von links | ca. 6 m bis zum Motor |
| **LED-Streifen ② Tor** (WS2815, 90 LEDs) | Torlaibung Beifahrerseite | Einspeisekabel 4-adrig, meist JST-SM: +12 V, GND, DI, BI | **J18** Schraubklemme: 1 = +12 V, 2 = DATA, 3 = GND | **LiYY 3 × 0,75 mm²**; BI am Streifen mit GND verbinden | oben, 4. von links | 3–5 m (über 5 m Datenverstärker) |
| **VL53L1X** Auto-Erkennung (optional) | Halter am Ende der Torschiene, Fahrerseite | Lötpunkte am Modul | **J11** JST-XH 4 | **Netzwerk-Patchkabel** | oben, 5. von links | ca. 2,5 m, max. 3 m |
| **TF-Luna ①** Lichtschranke | Torlaibung unten, quer über die Einfahrt | wie TF-Luna ② | **J17** JST-XH 4 (Aufdruck „TF-LUNA 2“) | **Netzwerk-Patchkabel** (Litze, Ø ≤ 5,8 mm) | **unten** | 1–2 m |
| AUX-Relais (optional, frei) | – | je nach Verbraucher | J7 Schraubklemme: NO / COM / NC, max. 30 V DC / 1 A | – | – | – |

> [!NOTE]
> **TF-Luna-Anschlüsse ab Firmware 1.1.3 getauscht:** Die Lichtschranke hängt an **J17**, das sitzt an der Unterkante direkt neben der Verschraubung unten. Der Laser an der Rückwand hängt an **J8**. Der Aufdruck auf der Platine ist noch der alte. So bleiben beide Kabel im Gehäuse kurz.

**Adernbelegung**

| Kabel | Ader → Anschluss |
|---|---|
| TF-Luna ② hinten, J8 (Netzwerkkabel, Farben nach T568B) | weiss-grün + braun: 5 V (Sensor Pin 1) ← Pin 1 · weiss-orange + weiss-braun: GND (Sensor Pin 4) → Pin 2 · grün: Luna-RX (Sensor Pin 2) ← Pin 3 · orange: Luna-TX (Sensor Pin 3) → Pin 4 · blau / weiss-blau: frei |
| TF-Luna ① Lichtschranke, J17 (Netzwerkkabel) | wie TF-Luna ②, braun und weiss-braun bleiben frei |
| VL53L1X, optional, J11 (Netzwerkkabel, max. ca. 3 m) | weiss-grün: 3,3 V → Pin 1 · weiss-orange: GND → Pin 2 · orange: SDA → Pin 3 · grün: SCL → Pin 4 · Rest frei |
| 12 V (2 × 0,82 CCA, doppelt) | rot: +12 V → J1 Pin 1 · schwarz: GND → J1 Pin 2 |
| LED-Streifen Tor (LiYY 3 × 0,75) | braun: +12 V → J18 Pin 1 · grün: DATA → J18 Pin 2 · weiss: GND → J18 Pin 3 |
| Motor + Reed (Cat, Farben nach T568B) | orange / weiss-orange: Klemme 1 / 2 → J4 · grün: + (Klemme 6 oder 7, vorher messen) → J6 Pin 1 · weiss-grün: − → J6 Pin 2 · blau: Tor offen → J13 Pin 2 · braun: Tor zu → J13 Pin 3 · weiss-blau: GND → J13 Pin 1 (an beide Kontakte) · weiss-braun: frei |

**Hinweise**
- **Cat-Kabel:** Patchkabel U/UTP mit Litzenadern (AWG 26/27) nehmen und die Stecker abschneiden. Litze lässt sich in JST-XH crimpen, steifes Verlegekabel bricht dort. Ø bis ca. 6 mm passt in die M12-Verschraubung (Klemmbereich meist 3–6,5 mm). In den Schraubklemmen J4 und J6 Aderendhülsen 0,25 mm² verwenden.
- **Reedkontakte:** Beim Motor das Cat-Kabel in einer kleinen Abzweigdose (z. B. WAGO 221) auf die Motorklemmen und die beiden Reedkontakte aufteilen. Die GND-Ader (weiss-blau) geht an beide Kontakte.
- **TF-Luna ②:** Das Kabel ist ca. 10–12 m lang. 5 V und GND laufen über je zwei Adern, weil dünne CCA-Adern sonst zu viel Spannung verlieren könnten; der TF-Luna arbeitet ab 3,7 V. Vor dem Einbau 5 V am Sensor messen. Bei Aussetzern Sensor und Firmware auf 19200 Baud stellen. Der Sensor misst auch, ob ein Auto in der Garage steht (Einstellung „Auto erkannt unter“, Standard 300 cm).
- **LED-Streifen Tor:** DATA bis ca. 5 m ohne Verstärker. Strom max. 2 A (PTC F3). Fest in der Torlaibung montiert, darum ist kein Spiralkabel nötig.
- **12 V:** Bei 3 A und 6 m fallen mit 2 × 0,82 mm² CCA einfach ca. 1,2 V ab, doppelt verlegt ca. 0,6 V (gerechnet). Rot mit rot und schwarz mit schwarz an beiden Enden mit WAGO 221 verbinden, von dort ein kurzes einzelnes Stück zu J1.
- **Netzwerkkabel prüfen:** Farben am Kabel kontrollieren. Hat es einen Schirm, diesen nur am Controller an GND legen. Adern am besten an ein fertiges JST-XH-Kabel löten.
- **Verschraubungen:** Alle 6 werden mit Gummiring, aber ohne Gegenmutter von aussen in das gedruckte M12 × 1,5-Gewinde gedreht (oben 5, unten 1). Die Gewinde sitzen in zwei Einschüben, die sich samt Kabeln nach vorne aus dem Unterteil ziehen lassen. JST-Stecker erst anlöten, wenn das Kabel durch die Verschraubung gesteckt ist.
- **Reihenfolge oben** (von vorne gesehen, links nach rechts): TF-Luna ②, 12 V, Motor + Reed, LED Tor, VL53L1X. Sie folgt der Lage der Stecker auf der Platine (J8 links, Schraubklemmen rechts).

## 🔧 Hardware – alle Teile einzeln

### Module, Sensoren und Zubehör (selbst kaufen)

| Teil | Menge | Wofür | Anschluss |
|---|---:|---|---|
| **Benewake TF-Luna** (Laser-Abstand, UART) | 2 | ① quer im Tor als Lichtschranke · ② an der Rückwand: Abstand Auto ↔ Wand (Einparkhilfe) und Auto-Erkennung | ① J17, ② J8 |
| **HLK-LD2410C** (24-GHz-Radar) | 1 | Präsenz: Licht automatisch, Display wecken, Einparken erkennen | J9 |
| **SHT40**-Modul | 1 | Temperatur und Luftfeuchte (im Gehäuse unten bei der Lüftung) | J12 (I²C) |
| **BH1750**-Modul | 1 | Umgebungslicht → Helligkeit von Display und Tastern | J10 (I²C, gleicher Bus, eigener Stecker) |
| **Reedkontakt** (Schliesser) mit Magnet | 2 | Tor ganz offen / Tor geschlossen | J13 |
| **4"-SPI-Display ST7796S** 480 × 320 mit **kapazitivem Touch FT6336U** | 1 | Bedienteil (resistiver Touch XPT2046 geht nicht) | J19, Flachbandkabel 2 × 7 |
| **Cherry-MX-kompatible Schalter** (Plate- oder PCB-Mount) | 4 | Tor auf · Tor zu · Stopp · Licht – rasten in die gedruckte Schalterplatte ein | J15 (Drähte) |
| **LED-Streifen WS2815**, 12 V, 60 LED/m, 10 mm | ca. 0,5 m (30 LEDs) | Band um die Gehäusefront | J3 (Strom + Daten nach der 4. Taster-LED) |
| **LED-Streifen WS2815**, 12 V, 60 LED/m | ca. 1,5 m (90 LEDs) | Torlaibung: Parkanzeige und Warnblinken | J18 |
| **Netzteil 12 V**, mindestens 5 A | 1 | Versorgung von Controller und LED-Streifen | J1 |
| **Pigtail U.FL (IPEX MHF I) → RP-SMA-Einbaubuchse**, ca. 15 cm, Kabel 1,13 mm | 1 | vom ESP-Modul zur Antennenbuchse in der linken Gehäusewand (Bohrung 6,5 mm) | U1 (U.FL) |
| **WLAN-Antenne 2,4 GHz, RP-SMA-Stecker**, 2–3 dBi, mit Knickgelenk | 1 | externe Antenne, muss zum Pigtail passen: beide RP-SMA oder beide SMA (Gerät 1: SMA, Buchse mit Loch, Antenne mit Stift) | Pigtail |
| Kabelverschraubung M12 × 1,5 (Klemmbereich ca. 3–6,5 mm) | 6 | 5 oben, 1 unten, alle ohne Gegenmutter in das gedruckte Gewinde eingedreht | – |
| Ruthex-Einsätze M3 × 5,7 + Zylinderkopfschrauben M3 (DIN 912) | 16 Einsätze, 8 × M3 × 8, 8 × M3 × 6 | M3 × 8: Platine (4) + Seitenschrauben Front/Unterteil (4, Einsätze) · M3 × 6: Schalterplatte (4) + Display (4), je in Einsätze | – |
| Flachbandkabel 14-polig + 2 IDC-Buchsen 2 × 7 | 1 | Display ↔ Hauptplatine | J19 |
| JST-XH-5-Pigtail, ca. 15–20 cm (aus dem XH-5-Set) + etwas Schaltdraht | 1 | MX-Schalter direkt verdrahten: 1 = GND (an alle 4 Schalter), 2 = Tor auf, 3 = Tor zu, 4 = Stopp, 5 = Licht | J15 |
| **Cat-5e/6-Patchkabel U/UTP** mit Litzenadern (AWG 26/27), Ø ≤ 5,8 mm, Stecker abschneiden | 1 × 50 m (vorhanden, wird aufgeteilt) | TF-Luna ② (ca. 12 m), TF-Luna ① (ca. 2 m), VL53L1X (ca. 2,5 m), Motor (Klemme 1 + 2, 6 + 7) und Reedkontakte – siehe [Kabelanschlüsse](#-kabelanschlüsse) | J8, J17, J11, J4, J6, J13 |
| Abzweigdose + WAGO 221 | 1 | beim Motor: Cat-Kabel auf Motorklemmen und Reedkontakte aufteilen | – |
| Litze 2-adrig 0,82 mm² (18 AWG, CCA) | 15,3 m (vorhanden) | 12 V vom Netzteil, ca. 6 m doppelt verlegt | J1 |
| Litze 3-adrig 0,75 mm² (18 AWG) | 5 m (vorhanden, Weg vorher messen) | LED-Streifen am Tor | J18 |
| Aderendhülsen 0,25 mm² und 0,75 mm² | nach Bedarf | Cat-Adern bzw. Litze in den Schraubklemmen | J1, J4, J6, J18 |
| 3D-Druckteile | 6 Teile + Testteil, Schalterplatte mit Lichtschächten | Gehäuse, siehe [`gehaeuse/DRUCKEN.md`](gehaeuse/DRUCKEN.md) | – |

> [!NOTE]
> **Kein Wassersensor vorgesehen.** J14 (Aufdruck „RESERVE“) ist ein freier Reserve-Eingang für einen Kontakt gegen GND, an J11 (Aufdruck „I2C VL53L1X“) kann der Autosensor VL53L1X (ab Firmware 1.2.0 unterstützt, optional). J10 trägt ab v1.1.4 den BH1750. Diese Stecker können unbestückt bleiben. Ein Beispiel für J14 steht auskommentiert in der Firmware.

### Hauptplatine (110 × 80 mm)

<details>
<summary><b>Von JLCPCB bestückt (SMD)</b> – 34 Positionen</summary>

| Teil / Wert | Ref. | Menge | Hinweis |
|---|---|---:|---|
| PTC 3A hold | F1 | 1 | rückstellende Sicherung 2920, 3 A / 33 V · LCSC C2943634 |
| SS54 | D1 | 1 | Verpolschutz Schottky 5A · LCSC C22452 |
| 10uF/25V | C1, C2 | 2 | 1206, 50 V · LCSC C13585 |
| 100nF | C3, C4, C9, C11, C13, C14, C15, C16, C20, C21, C22, C23, C24, C25, C26, C30, C31, C32, C33 | 19 | LCSC C49678 |
| TPS54202DDCR | U2 | 1 | Buck 12V->5V 2A · LCSC C191884 |
| 10uH 3A | L1 | 1 | Sunlord SWPA6045S100MT · LCSC C79272 |
| 100k 1% | R1 | 1 | LCSC C149504 |
| 13k 1% | R2 | 1 | LCSC C17455 |
| 22uF/10V | C5, C6 | 2 | LCSC C45783 |
| USB-C | J2 | 1 | LCSC C165948 |
| 5.1k | R3, R4 | 2 | LCSC C27834 |
| SS34 | D2 | 1 | LCSC C8678 |
| AMS1117-3.3 | U3 | 1 | LCSC C6186 |
| 10uF | C7, C10 | 2 | LCSC C15850 |
| 22uF | C8 | 1 | LCSC C45783 |
| ESP32-S3-WROOM-1U-N16R8 | U1 | 1 | U.FL für externe Antenne · LCSC C3013946 |
| 10k | R5, R6, R8, R40, R41, R42, R43, R44, R45, R46, R62, R63 | 12 | LCSC C17414 |
| 1uF | C12 | 1 | LCSC C28323 |
| RESET | SW1 | 1 | LCSC C318884 |
| BOOT | SW2 | 1 | LCSC C318884 |
| LED grün | D5 | 1 | LCSC C2297 |
| 1k | R9, R12, R14, R16, R21, R60 | 6 | LCSC C17513 |
| AO3400A | Q1, Q2, Q3, Q4, Q5 | 5 | LCSC C20917 |
| 100k | R13, R15, R17, R22, R61 | 5 | LCSC C149504 |
| AO3401A | Q6 | 1 | P-FET Backlight-Schalter · LCSC C15127 |
| PCA9555PW | U8 | 1 | 16-Bit-I2C-Expander, Adr. 0x20 · LCSC C128392 |
| 1N4148W | D3, D6, D7, D8, D9 | 5 | LCSC C81598 |
| 4.7k 1206 | R7 | 1 | LCSC C17936 |
| PC817 (SMD) | U5 | 1 | PC817B · LCSC C3025163 |
| PTC 2A hold | F2, F3 | 2 | LED-Streifen max. 2 A über Platine · LCSC C139284 |
| 74AHCT1G125 | U6, U7 | 2 | Pegelwandler 3,3V->5V · SN74AHCT1G125DBVR, LCSC C7484 |
| 330 | R20, R23, R30, R31, R32, R33, R34, R35, R36 | 9 | LCSC C17630 |
| 4.7k | R50, R51 | 2 | LCSC C17673 |
| WS2812B-2020 | D10, D11, D12, D13 | 4 | Taster-LEDs unter den Lichtschächten (ab v1.2) · WS2812B-2020-V6, LCSC C52917434 · Drehung in der JLC-Vorschau geprüft (0°, keine Korrektur) |

Alle LCSC-Nummern am 01.12.2026 bei JLCPCB live geprüft (lieferbar), WS2812B-2020-V6 C52917434 am 08.12.2026 (ersetzt C965555 ohne Lagerbestand; gleiche Pinbelegung und Pads; Extended, „Standard Only“, MSL 5a → wird ausgeheizt). Die Drehungen in `JLCPCB_CPL.csv` sind für JLC korrigiert und in der Bestückungsvorschau kontrolliert.
</details>

**Selbst löten (THT):**

| Teil / Wert | Ref. | Menge | Hinweis |
|---|---|---:|---|
| 12V IN | J1 | 1 | +12V (Pin1) / GND (Pin2) |
| EXP 2x8 | J16 | 1 | Erweiterung, Stiftleiste 2x8 oder unbestückt |
| DISPLAY 2x7 | J19 | 1 | Wannenstecker 2x7, 2,54 mm |
| G5V-1-DC5 | K1, K2, K3 | 3 | Kontakte max. 30 V DC / 1 A |
| TOR IMPULS | J4 | 1 | an Chamberlain Klemme 1+2 |
| TOR STOPP | J5 | 1 | an Chamberlain Klemme 4+5 (Öffner) |
| BLINK IN | J6 | 1 | an Chamberlain Klemme 6+7, 10-30 V |
| AUX NO/COM/NC | J7 | 1 |  |
| LED1 GEHÄUSE 12V/DATA/GND | J3 | 1 | Daten kommen aus der 4. Taster-LED (D13) |
| LED2 TOR 12V/DATA/GND | J18 | 1 |  |
| Summer passiv 5V | BZ1 | 1 | passiver (magnetischer) Summer, 12 mm |
| TF-LUNA | J8 | 1 | ab FW 1.1.3: TF-Luna ② Rückwand (Einparkhilfe) |
| LD2410C | J9 | 1 |  |
| TASTER | J15 | 1 | ab v1.2 JST-XH 5: 1 = GND, 2–5 = Taste 1–4, Drähte direkt an die MX-Schalter |
| I2C BH1750 | J10 | 1 | BH1750 (Lichtsensor), eigener Stecker |
| TF-LUNA 2 | J17 | 1 | ab FW 1.1.3: TF-Luna ① Lichtschranke (Kabel von unten) |
| I2C VL53L1X | J11 | 1 | Autosensor VL53L1X (optional, ab FW 1.2.0) |
| I2C SHT40 | J12 | 1 | SHT40 |
| REED | J13 | 1 | ab v1.1.4 JST-XH 4 (Pin 4 frei), damit alle kleinen Stecker gleich sind |
| WASSER | J14 | 1 | Reserve-Eingang (Kontakt gegen GND), kein Sensor vorgesehen – Stecker optional |

Die CSV-Datei dazu: [`pcb/Stueckliste_komplett.csv`](pcb/Stueckliste_komplett.csv).

## 💡 Tastenbeleuchtung

<p align="center">
  <img src="gehaeuse/tasten-licht.png" alt="Schnitt durch Taste, Lichtschacht und Platine" width="640">
</p>

Seit v1.2 gibt es **keine eigene Tasterplatine** mehr. Die vier RGB-LEDs sitzen direkt auf der Hauptplatine, das Gehäuse bringt das Licht nach vorne:

- **LEDs:** 4 × WS2812B-2020 (D10–D13, je 100 nF daneben), jeweils unter dem **äusseren Flügel** der Kappe – die Kappe ist 26 mm breit, der MX-Schalter nur 14 mm, daneben ist Platz.
- **Lichtschacht:** An der Rückseite der Schalterplatte hängt pro Taste ein Schacht (innen 4 × 7 mm, 18 mm lang). Er endet 2 mm über der LED und öffnet sich vorne durch ein Fenster in der Platte in die Kammer aus Führungshülse, Platte und Kappe.
- **Kappe:** transluzent gedruckt (PETG Translucent, 100 % Füllung) mit dunkel eingelegtem Symbol. Gedruckt wird das Material milchig, nicht klar – das verteilt das Licht. Schalterplatte und Frontteil sind deckend, damit nichts zur Nachbartaste durchscheint.
- **Schalter:** rasten in die 1,5-mm-Schalterplatte ein und werden direkt verdrahtet: gemeinsame Masse plus ein Draht pro Taste an **J15 (JST-XH 5)** – 1 = GND, 2 = Tor auf, 3 = Tor zu, 4 = Stopp, 5 = Licht.
- **Kette:** U6 → D10 Tor auf (oben links) → D11 Tor zu (oben rechts) → D12 Stopp (unten links) → D13 Licht (unten rechts) → J3 DATA → Gehäuse-Band. Gleiche Reihenfolge wie vorher, die Firmware bleibt gleich (LED 0–3).
- **BH1750:** hinten auf die Schalterplatte kleben, Sensor auf das 5-mm-Loch in der Mitte.

Die Lage der Schächte steht in `gehaeuse/garage-gehaeuse.scad` (`LED_U`, `LED_DV`, `SHAFT_*`) und muss zu `pcb/scripts/gen_board.py` (`LED_Y`, `LED_DV`) passen. Die alte Tasterplatine liegt nur noch als Referenz in [`archiv/v1.1-tasterplatine/`](archiv/v1.1-tasterplatine/).

## 🛠️ Selbst neu bauen

Die Platinen werden vollständig per Skript erzeugt (KiCad 7 Python-API + Freerouting):

```bash
sudo apt install kicad kicad-footprints openscad xvfb librsvg2-bin default-jre
# Freerouting 1.9: https://github.com/freerouting/freerouting/releases
export FREEROUTING=/pfad/zu/freerouting.jar

bash pcb/scripts/build.sh                     # Hauptplatine generieren + routen + DRC
(cd pcb/scripts && python3 make_outputs.py)   # Gerber, BOM/CPL, Vorschau

bash gehaeuse/build.sh                        # alle STL, Druckprüfung, Plattenbilder, Bambu-Studio-3MF
```

Das Autorouting ist nicht deterministisch – bleibt eine Verbindung offen („Unverbunden: 1“), einfach erneut ausführen.

## 📋 Status

- ✅ Hauptplatine: geroutet, KiCad-DRC 0 unverbundene Pads, 0 Abstandsfehler (nur Hinweise zu Beschriftung/Footprint-Bibliotheken)
- ✅ Tastenbeleuchtung v1.2: LEDs auf der Hauptplatine, Lichtschächte an der Schalterplatte; Bauteile unter den Schachtwänden geprüft (nur flache SMD-Teile). Helligkeit erst am Prototyp prüfbar
- ✅ Firmware 1.2.0: kompiliert mit ESPHome 2026.12.2, Tor-Logik und Display am PC getestet (`firmware/test/`) – **noch nicht auf der Hardware**
- ✅ Gehäuse: STL und Bambu-Studio-Projekt (P2S) aus der `.scad` erzeugt, automatisch auf schwebende Teile und Überhänge geprüft. Masse von Display und MX-Schalter sind Annahmen – Testteil zuerst drucken
- ⏳ Offen: Ansicht „Tor fährt“ mit Prozentanzeige, Prototyp bauen und testen

Details und bekannte Einschränkungen: [docs/ANLEITUNG.md](docs/ANLEITUNG.md#offene-punkte--bekannte-einschränkungen)
