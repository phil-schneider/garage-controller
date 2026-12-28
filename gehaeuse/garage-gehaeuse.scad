// =====================================================================
//  Garage-Controller v1.2 – Gehäuse (parametrisch, OpenSCAD)
//  Hochformat, Front mit 4"-Display, 4 beleuchteten MX-Tastern (LEDs auf der Hauptplatine,
//  Lichtschächte an der Schalterplatte – keine eigene Tasterplatine mehr),
//  LED-Rahmen in einer Nut, Kabel oben (4 × M12) und unten (1 × M12, Lichtschranke),
//  externe WLAN-Antenne (RP-SMA-Einbaubuchse) auf der linken Seitenwand oben.
//
//  Teile (PART unten wählen oder per Kommandozeile -D 'PART="front"'):
//    front      Frontteil (Display, Taster-Führungen, LED-Nut)  – mit der Front nach unten drucken
//    tray       Unterteil / Wandteil (Platine, Kabel oben, Lüftung + USB + Lichtschranke unten, Antennenbuchse links)
//    diffusor   LED-Abdeckung für die Nut – transparent/milchig drucken (PETG natur)
//    difftest   Teststück zur Abdeckung: 3 Dicken nebeneinander (DIFF_TEST), über den leuchtenden Streifen halten
//    kabelleiste  Einschub oben mit 5 Gewinden, samt Kabeln herausnehmbar
//    kabelstein   Einschub unten mit 1 Gewinde (Lichtschranke)
//    usbdeckel  Abdeckung zum Einstecken für den USB-Ausschnitt
//    gewindetest  Teststück: 3 gedruckte M12-Gewinde (1/2/3 Stege), Sparversion
//    platte     Schalterplatte für 4 × MX-Schalter (1,5 mm) mit 4 Lichtschächten – deckend drucken,
//               Front nach unten (Schächte zeigen nach oben)
//    kappen     4 Tastenkappen 26 × 14 mm mit Symbolen – transluzent drucken
//    symbole    Symbol-Einlagen der Kappen (Mehrfarbdruck mit AMS, sonst weglassen)
//    test       Testteil für Passungen (MX, Kappenführung, Einsätze, Verschraubung, Antenne)
//    testkappe  eine Kappe zum Testteil (testsymbol = ihre Einlage)
//    assembly   Gesamtansicht mit Platine und Display (nur Vorschau)
//
//  Alle Teile liegen bereits in Druckorientierung (z = 0 ist das Druckbett).
//  STL/3MF neu erzeugen: ./build.sh   – Druckanleitung: DRUCKEN.md
//
//  ALLE MASSE VOR DEM DRUCK AN DEN ECHTEN TEILEN PRÜFEN (Display-Modul,
//  MX-Schalter, Kabelverschraubungen). Werte in mm.
// =====================================================================

PART = "assembly";

$fn = 48;

// ---------------- Aussenmasse ----------------
W     = 96;     // Breite
H     = 172;    // Höhe (158 aus dem Entwurf reicht mit 4"-Modul + 2 Tastenreihen nicht)
D     = 42;     // Tiefe gesamt
R     = 6;      // Eckenradius aussen
WALL  = 2.5;    // Wandstärke
DF    = 15;     // Tiefe Frontteil
DB    = D - DF; // Tiefe Unterteil
FRONT_T = 3;    // Stärke Frontplatte
CLR   = 0.25;   // Spiel Steckverbindung Front/Unterteil
LIP_H = 5;      // Steckrand des Frontteils (ragt ins Unterteil)
LIP_T = 2;

// ---------------- LED-Nut (Rahmen) ----------------
GR_IN    = 2;   // Abstand Nut zur Aussenkante
GR_W     = 5.5; // Nutbreite (12-V-COB WS2812B, gemessen 4,7 × 2,4 mm, 20.12.2026)
GR_D     = 7;   // Nuttiefe (Streifen 2,4 + Lichtweg 3,8 + Diffusor 0,8)
GR_WALL  = 1.6; // Innenwand der Nut
GR_FLOOR = 1.2; // Boden der Nut
DIFF_T   = 0.8; // Stärke Diffusor (COB leuchtet schon gleichmässig, darum dünn; Entscheid Philipp 23.12.2026)
DIFF_TEST = [0.8, 1.2, 2.0];  // Dicken im Teststück, je 25 mm lang

// ---------------- Display-Modul (4", ST7796S, kapazitiv) ----------------
// Gemessen am 20.12.2026 (Projekt-Doc display-masse.md), mit dem Passrahmen (passrahmen.scad) geprüft.
// "oben" = Kante mit der Stiftleiste; links/rechts von vorne aufs Glas gesehen.
MOD_W   = 60.9;   // Modul-Leiterplatte Breite
MOD_H   = 108.1;  // Modul-Leiterplatte Höhe
MOD_T   = 6.58;   // Glas vorne bis Rückseite Leiterplatte (ohne Stiftleiste)
MOD_PCB_T = 1.6;  // Leiterplatte des Moduls
GLASS_TOP = 7.2;  // Modul-Oberkante bis Glaskante
GLASS_H = 94.5;   // Glas Höhe (Breite = MOD_W)
ACT_W   = 55.7;   // sichtbare Fläche
ACT_H   = 83.5;
ACT_TOP = GLASS_TOP + 8.5;   // Modul-Oberkante bis sichtbare Fläche (15,7)
ACT_DX  = 2.2 + ACT_W/2 - MOD_W/2;   // Versatz Bildmitte gegen Modulmitte (−0,4 = nach links)
WIN_CLR = 0.5;    // Fenster je Seite grösser als die Bildfläche
MOD_HOLE_DU = 54.8;  MOD_HOLE_DV = 102.2;   // Befestigungslöcher Ø 3,0, Mitte–Mitte
MOD_TOP = 12.0;   // Gehäuse-Oberkante bis Modul-Oberkante (12 statt 14,5: Platz für die unteren Dome über den Tastenführungen)

// ---------------- Taster ----------------
CAP_W   = 26;   CAP_H = 14;     // Tastenkappe
CAP_CLR = 0.4;                  // Spiel je Seite in der Führung
BTN_DX  = 17;                   // Spaltenmitte ±x
BTN_ROW1 = 131.4;               // Abstand Oberkante -> Mitte obere Reihe
BTN_PITCH = 18;                 // Reihenabstand
SLEEVE_T = 1.6;                 // Wand der Kappenführung
PLATE_Z  = 10.6;                // Tiefe Oberkante Schalterplatte ab Front
PLATE_T  = 1.5;                 // MX-Platte 1,5 mm
MX_HOLE  = 14.0;                // MX-Ausschnitt
STEM_TOP = 11.6;                // MX: Stössel-Oberkante über Platte (NACHMESSEN)
CAP_TOP_T = 2.5;                // Kappendicke
LIGHT_D  = 3;                   // Lichtfenster für BH1750 (Mitte zwischen den Tasten)
SYM_T    = 0.8;                 // Symboltiefe in der Kappe (= Höhe der Symbol-Einlage für den Mehrfarbdruck)

// ---------------- Tastenbeleuchtung (v1.2) ----------------
// Je Taste eine WS2812B-2020 auf der Hauptplatine unter dem äusseren Flügel der Kappe (die Kappe ist
// 26 mm breit, der MX-Schalter nur 14 mm). Ein Schacht an der Rückseite der Schalterplatte führt das
// Licht durch ein Fenster in der Platte in die Kammer aus Hülse, Platte und Kappe; die transluzente
// Kappe leuchtet dann als Ganzes. Lage muss zu pcb/scripts/gen_board.py passen (LED_Y, LED_DV, SHAFT_IN).
LED_U      = 27.6;          // Schachtmitte ab Gehäusemitte (u)          -> gen_board.py: LED_Y = 38 ∓ 27,6
LED_DV     = [-1.5, 3.0];   // Versatz der Schachtmitte in v (obere, untere Reihe) -> gen_board.py: LED_DV
SHAFT_IN   = [4.0, 7.0];    // Innenmass (u, v)
SHAFT_WALL = 1.0;
SHAFT_CUT_R = 0.8;          // rechte Schächte aussen schmaler: Luft zu den Schraubklemmen J3/J18 (gemessen 28.12.2026: ca. 10,9 mm ab Platinenrand)
function shaft_cut(s) = s[0] > 0 ? SHAFT_CUT_R : 0;
SHAFT_GAP  = 2.0;           // Luft zwischen Schachtende und Platinenoberfläche (flache SMD-Teile darunter)

// ---------------- Platine im Unterteil ----------------
FLOOR    = 3;     // Rückwand
STANDOFF = 5;     // Abstand Platine – Rückwand
PCB_T    = 1.6;
PCB_U0   = -38;   // u = PCB_U0 + y_Platine   (Modulseite mit U.FL links)
PCB_V0   = WALL + 1.5;   // v = PCB_V0 + x_Platine (USB unten)
PCB_HOLES = [[3.5,3.5],[99.5,76.5],[3.5,41],[99.5,65.5]];   // x,y laut gen_board.py
USB_Y    = 16;    // USB-C (J2) bei y = 16 auf der Platine

// ---------------- Kabel / Lüftung / Montage ----------------
GLAND_D  = 12.5;                 // M12 × 1,5 Kabelverschraubung
GLAND_X  = [-38, -19, 0, 19, 38];   // 5 Stück (28.12.2026: VL53L1X dazu), ohne Gegenmutter (gemessen 19,1 mm über Ecken, passt nicht)
GLAND_Z  = 12;                   // Höhe ab Rückseite
// Verschraubung unten (TF-Luna 1 / Lichtschranke). Die Platine sitzt direkt an der Unterkante,
// darum keine Gegenmutter innen: die M12-Verschraubung wird von aussen in einen Sockel
// eingedreht (Kernloch, Gewinde mit M12×1,5-Gewindebohrer nachschneiden oder direkt eindrehen).
// Lage: rechts neben dem Befestigungsloch H3, innen darunter nur flache SMD-Teile (D1, F1).
GLAND_B_X    = 9.5;    // Mitte ab Gehäusemitte (u)
GLAND_B_Z    = 15;     // Höhe ab Rückseite: Kabel läuft innen knapp über den flachen Bauteilen
// Mitgedrucktes Innengewinde M12 × 1,5 (oben und unten). GLAND_TH = Aussen-Ø des Gewindes im Druck,
// drei Stufen im Teststück (PART = "gewindetest"), dann hier die passende eintragen.
GLAND_TH_TEST = [12.2, 12.4, 12.6];
GLAND_TH     = 12.7;   // Test 28.12.2026: nur 12,6 (3 Stege) liess sich eindrehen; +0,1, weil das Gewinde hier länger ist
GLAND_TH_H   = 0.75;   // Gewindetiefe je Seite
GLAND_P      = 1.5;    // Steigung
GLAND_T_D    = 17.5;   // Sockel oben: Durchmesser
GLAND_T_L    = 7;      // Sockel oben: Gewindelänge ab Aussenfläche
USB_W = 16; USB_H = 10;  // USB-C-Ausschnitt: Steckergehäuse gemessen 11,8 × 6,0 mm, Reserve für andere Stecker
USB_Z = 11.2;          // Mitte ab Rückseite (FLOOR + STANDOFF + PCB_T + 1,6)
GLAND_B_BOSS = 4.5;    // Sockel aussen: 2,5 mm Wand + 4,5 mm = 7 mm Gewinde, nichts ragt nach innen
GLAND_B_D    = 18;     // Sockel-Durchmesser
INSERT_D = 4.0;  INSERT_L = 5.7; // M3-Gewindeeinsatz
// v1.1.4: nur M3-Zylinderkopfschrauben (DIN 912, M3 × 6 / M3 × 8) und Ruthex-Einsätze M3 × 5,7
INSERT_HOLE = INSERT_L + 1;   // Bohrtiefe Einsatz (Ruthex: min. 6,7 mm)
INSERT_BOSS = 7.5;            // Dom-Ø für Einsatz (Ruthex: Wand min. 1,6 mm)
M3_CLEAR = 3.4;               // Durchgang M3
SIDE_SCREW_Y = [40, 130];

// ---------------- WLAN-Antenne (ESP32-S3-WROOM-1U) ----------------
// RP-SMA-Einbaubuchse (Gewinde 1/4"-36 UNS = 6,35 mm) des Pigtails, Mutter innen.
// Linke Seitenwand oberhalb der Platine: innen frei, Pigtail (15 cm) läuft vom
// U.FL-Stecker des Moduls im Spalt zwischen Platinenrand und Wand nach oben.
ANT_HOLE = 6.5;   // Bohrung für die Buchse      -> an der eigenen Buchse NACHMESSEN
ANT_FLAT = 0;     // Abflachung gegen Verdrehen (Schlüsselweite, z. B. 5.8), 0 = rundes Loch
ANT_Y    = 140;   // Höhe auf der Seitenwand (Seitenschraube bei 130, Kabelverschraubungen bei 172)
ANT_Z    = 14;    // Mitte ab Rückseite (Steckrand des Frontteils beginnt bei DB - LIP_H = 22)
ANT_PAD  = 12;    // Planfläche aussen für Antennenfuss / Zahnscheibe (0,4 mm tief)

// =====================================================================
module rr(w, h, r) { offset(r) square([w - 2*r, h - 2*r], center = true); }
module rrH(w, h, r) { translate([0, H/2]) rr(w, h, r); }        // auf Gehäuse-Mitte
module ring(w1, h1, r1, w2, h2, r2) { difference() { rrH(w1, h1, r1); rrH(w2, h2, r2); } }

function ytop(d) = H - d;                                       // Abstand von oben -> y
btn_pos = [for (r = [0, 1]) for (c = [-1, 1]) [c * BTN_DX, ytop(BTN_ROW1 + r * BTN_PITCH)]];
// Achtung Seitenlage: front() liegt mit der Vorderseite auf z = 0 (Druckbett). Von vorne gesehen ist
// rechts = −x. Seitenabhängige Masse des Frontteils deshalb mit umgekehrtem Vorzeichen (fx).
function fx(x) = -x;
act_c   = [fx(ACT_DX), ytop(MOD_TOP + ACT_TOP + ACT_H/2)];
mod_c   = [0, ytop(MOD_TOP + MOD_H/2)];
light_c = [0, ytop(BTN_ROW1 + BTN_PITCH/2)];
gr_inner = GR_IN + GR_W;                                         // Innenkante Nut (Einzug)
SL_W = CAP_W + 2*CAP_CLR + 2*SLEEVE_T;
SL_H = CAP_H + 2*CAP_CLR + 2*SLEEVE_T;
plate_w = 2*BTN_DX + SL_W + 12;
plate_h = BTN_PITCH + SL_H;
plate_c = [0, ytop(BTN_ROW1 + BTN_PITCH/2)];
plate_bosses = [for (sx = [-1, 1]) for (sy = [-1, 1]) [sx * (plate_w/2 - 3.5), plate_c[1] + sy * (plate_h/2 - 4)]];
// Lichtschächte: [u, v] je Taste (Reihenfolge wie btn_pos: oben links, oben rechts, unten links, unten rechts)
shaft_pos = [for (r = [0, 1]) for (c = [-1, 1]) [c * LED_U, ytop(BTN_ROW1 + r * BTN_PITCH) + LED_DV[r]]];
// Schachtlänge: Rückseite Schalterplatte bis SHAFT_GAP über der Platinenoberfläche
SHAFT_L  = (D - (FLOOR + STANDOFF + PCB_T) - SHAFT_GAP) - (PLATE_Z + PLATE_T);
// Display: 4 Dome mit Ruthex-Einsatz, Modul von hinten mit M3 × 6 angeschraubt (ersetzt die Klemmbügel, 20.12.2026)
mod_holes = [for (sx = [-1, 1]) for (sy = [-1, 1]) [sx * MOD_HOLE_DU/2, mod_c[1] + sy * MOD_HOLE_DV/2]];
MOD_BOSS_H = MOD_T - MOD_PCB_T;                                  // Frontplatte innen bis Vorderseite Modul-Leiterplatte
glass_c = [0, ytop(MOD_TOP + GLASS_TOP + GLASS_H/2)];
// LED-Streifen: Einspeisung unten links (Tasche für Schrumpfschlauch + Schlitz für 3 Adern, gemessen 5,6 mm breit)
gr_mid_x = W/2 - GR_IN - GR_W/2;
LED_FEED = [fx(-gr_mid_x), 22];   // Mitte der Tasche, von vorne gesehen unten links
LED_FEED_W = 7.5;  LED_FEED_L = 10;   // 7,5: Schlitz endet 0,25 mm vor dem Dom der Schalterplatte

// =====================================================================
//  FRONTTEIL  (z = Tiefe ab Frontfläche, Druck mit Front nach unten)
// =====================================================================
module front() {
    difference() {
        union() {
            linear_extrude(FRONT_T) rrH(W, H, R);                                   // Frontplatte
            linear_extrude(DF) ring(W, H, R, W - 2*WALL, H - 2*WALL, R - WALL);     // Seitenwände
            translate([0, 0, DF - 0.01])                                             // Steckrand
                linear_extrude(LIP_H) ring(W - 2*WALL - 2*CLR, H - 2*WALL - 2*CLR, R - WALL,
                                          W - 2*WALL - 2*CLR - 2*LIP_T, H - 2*WALL - 2*CLR - 2*LIP_T, R - WALL - LIP_T);
            // Fase unter dem Steckrand: verbindet ihn mit der Seitenwand (der Rand sitzt CLR weiter innen
            // und würde sonst frei in der Luft beginnen). Schräge < 45°, druckt ohne Stützen.
            lip_chamfer();
            // Nut: Innenwand + Boden
            linear_extrude(GR_D + GR_FLOOR)
                ring(W - 2*gr_inner, H - 2*gr_inner, max(1, R - gr_inner),
                     W - 2*(gr_inner + GR_WALL), H - 2*(gr_inner + GR_WALL), max(0.5, R - gr_inner - GR_WALL));
            translate([0, 0, GR_D]) linear_extrude(GR_FLOOR)
                ring(W - 2*WALL + 0.5, H - 2*WALL + 0.5, R - WALL, W - 2*gr_inner - 0.5, H - 2*gr_inner - 0.5, max(1, R - gr_inner));
            // Kappenführungen (Hülsen) bis zur Schalterplatte
            for (p = btn_pos) translate([p[0], p[1], FRONT_T - 0.01])
                linear_extrude(PLATE_Z - FRONT_T + 0.01) difference() {
                    rr(SL_W, SL_H, 1.5); rr(CAP_W + 2*CAP_CLR, CAP_H + 2*CAP_CLR, 1);
                }
            // Schraubdome Schalterplatte
            for (b = plate_bosses) translate([b[0], b[1], FRONT_T - 0.01]) cylinder(d = INSERT_BOSS, h = PLATE_Z - FRONT_T + 0.01);
            // Display: 4 Dome für Ruthex-Einsätze an den Befestigungslöchern des Moduls,
            // zur Glasseite hin abgeflacht (die unteren liegen 0,8 mm über der Glaskante)
            difference() {
                for (h = mod_holes) translate([h[0], h[1], FRONT_T - 0.01]) cylinder(d = INSERT_BOSS, h = MOD_BOSS_H + 0.01);
                translate([glass_c[0], glass_c[1], 0]) cube([MOD_W + 2, GLASS_H + 0.6, 40], center = true);
            }
            // Dome für Seitenschrauben im Steckrand, nach unten mit 45°-Keil an die Seitenwand abgestützt
            for (sx = [-1, 1]) for (sy = SIDE_SCREW_Y) hull() {
                translate([sx * (W/2 - WALL - CLR - LIP_T - 3 + 0.01), sy, DF + LIP_H/2]) cube([6, 10, LIP_H], center = true);
                translate([sx * (W/2 - WALL - 0.5 + 0.05), sy, DF - 7.5 + 0.5]) cube([1.1, 10, 1], center = true);
            }
        }
        // LED-Nut
        translate([0, 0, -1]) linear_extrude(GR_D + 1)
            ring(W - 2*GR_IN, H - 2*GR_IN, R - GR_IN, W - 2*gr_inner, H - 2*gr_inner, max(1, R - gr_inner));
        // Einspeisung LED-Streifen (unten links): Tasche in der Nut (Schrumpfschlauch 2,7 mm hoch) und
        // Schlitz durch den Nutboden nach innen für die 3 Adern
        translate([LED_FEED[0], LED_FEED[1], GR_D / 2 + 0.5]) cube([GR_W, LED_FEED_L, GR_D + 1], center = true);
        translate([LED_FEED[0] - sign(LED_FEED[0]) * (LED_FEED_W - GR_W) / 2, LED_FEED[1], GR_D + GR_FLOOR / 2])
            cube([LED_FEED_W, LED_FEED_L, GR_FLOOR + 2], center = true);
        // Display-Fenster mit Fase
        translate([act_c[0], act_c[1], 0]) hull() {
            translate([0, 0, -0.01]) linear_extrude(0.01) square([ACT_W + 2*WIN_CLR + 2.2, ACT_H + 2*WIN_CLR + 2.2], center = true);
            translate([0, 0, FRONT_T - 1.2]) linear_extrude(1.3) square([ACT_W + 2*WIN_CLR, ACT_H + 2*WIN_CLR], center = true);
        }
        translate([act_c[0], act_c[1], -1]) linear_extrude(FRONT_T + 2) square([ACT_W + 2*WIN_CLR, ACT_H + 2*WIN_CLR], center = true);
        // Tastenöffnungen
        for (p = btn_pos) translate([p[0], p[1], -1]) linear_extrude(FRONT_T + 2) rr(CAP_W + 2*CAP_CLR, CAP_H + 2*CAP_CLR, 1);
        // Lichtfenster
        translate([light_c[0], light_c[1], -1]) cylinder(d = LIGHT_D, h = PLATE_Z + 2);
        translate([light_c[0], light_c[1], -0.01]) cylinder(d1 = LIGHT_D + 2, d2 = LIGHT_D, h = 1);
        // Schalterplatte und Display: Ruthex-Einsätze M3 (Schrauben M3 × 6), Sacklöcher – vorne bleibt die Front geschlossen
        for (b = plate_bosses) translate([b[0], b[1], PLATE_Z - INSERT_HOLE]) cylinder(d = INSERT_D, h = INSERT_HOLE + 1);
        for (h = mod_holes) translate([h[0], h[1], FRONT_T + MOD_BOSS_H - INSERT_HOLE]) cylinder(d = INSERT_D, h = INSERT_HOLE + 1);
        // Gewindeeinsätze M3 für Seitenschrauben (von aussen in den Steckrand einschmelzen)
        for (sx = [-1, 1]) for (sy = SIDE_SCREW_Y)
            translate([sx * (W/2 - WALL - CLR + 0.5), sy, DF + LIP_H/2]) rotate([0, sx * -90, 0]) cylinder(d = INSERT_D, h = INSERT_L + 1);
    }
}

// Schräger Ring von der Innenseite der Seitenwand (unten) zur Innenkante des Steckrands (oben)
module lip_chamfer() {
    ch = 3;                                         // Höhe der Fase
    in_w = W - 2*WALL; in_h = H - 2*WALL;           // Innenmass Seitenwand
    lip_w = in_w - 2*CLR - 2*LIP_T; lip_h = in_h - 2*CLR - 2*LIP_T;
    translate([0, 0, DF - ch]) difference() {
        linear_extrude(ch) rrH(in_w + 0.2, in_h + 0.2, R - WALL);
        hull() {
            translate([0, 0, -0.01]) linear_extrude(0.01) rrH(in_w - 0.02, in_h - 0.02, R - WALL);
            translate([0, 0, ch]) linear_extrude(0.02) rrH(lip_w, lip_h, R - WALL - LIP_T);
        }
    }
}

// =====================================================================
//  UNTERTEIL / WANDTEIL  (z = Höhe ab Rückseite)
// =====================================================================
function pcb_uv(p) = [PCB_U0 + p[1], PCB_V0 + p[0]];
module keyhole() {
    translate([0, 0, -1]) cylinder(d = 8.5, h = FLOOR + 2);
    translate([-2.25, 0, -1]) cube([4.5, 9, FLOOR + 2]);
    translate([0, 9, -1]) cylinder(d = 4.5, h = FLOOR + 2);
    // Senkung für Schraubenkopf auf der Innenseite
    translate([-4.25, 0, FLOOR - 1.2]) cube([8.5, 9, 2]);
    translate([0, 9, FLOOR - 1.2]) cylinder(d = 8.5, h = 2);
}
// Gewindeschneider, Achse z, rechtsgängig: Querschnitt mit Radius nach Gewindeprofil, verdreht extrudiert
module m12_cut(L, d) {
    N = 30; ro = d/2;
    function prof(t) = let (a = abs(2*t - 1)) ro - GLAND_TH_H * min(1, max(0, (a - 0.12) / 0.70));
    linear_extrude(L, twist = -360 * L / GLAND_P, slices = ceil(L / GLAND_P * 12), convexity = 10)
        polygon([for (i = [0 : N - 1]) let (w = 360 * i / N) prof(i / N) * [cos(w), sin(w)]]);
    cylinder(d1 = d + 0.8, d2 = d - 1.6, h = 1.2);   // Einlauffase
}
// Sockel mit Gewinde in der oberen Wand; Aussenfläche bei y = 0, Sockel nach innen (−y), bis z = 0 gefüllt
module gland_boss_top() {
    hull() {
        rotate([90, 0, 0]) cylinder(d = GLAND_T_D, h = GLAND_T_L);
        translate([-GLAND_T_D/2, -GLAND_T_L, -GLAND_Z]) cube([GLAND_T_D, GLAND_T_L, 1]);
    }
}
module gland_cut_top(d = GLAND_TH) { translate([0, 0.01, 0]) rotate([90, 0, 0]) m12_cut(GLAND_T_L + 1, d); }
module usb_window(w = USB_W, h = USB_H, r = 3) { offset(r) square([w - 2*r, h - 2*r], center = true); }

// ---- Herausnehmbare Kabeleinschübe (v3, 28.12.2026) ----
// Die Verschraubungen sitzen in zwei Einschüben, die von vorne (bei offenem Gehäuse) eingeschoben werden:
// kabelleiste (oben, 5 Stück) und kabelstein (unten, Lichtschranke). Das aufgesetzte Frontteil hält sie fest.
// So lässt sich das Gehäuse abnehmen, ohne die angelöteten JST-Stecker abzutrennen.
SL_CL   = 0.2;            // Spiel je Seite
SL_TOP  = DB - 0.1;       // Oberkante der Einschübe, knapp unter dem Frontteil
KEY_U   = [-28.5, 28.5];  // T-Nuten der Kabelleiste, zwischen den Verschraubungen
KEY_Z   = 21;             // Höhe T-Nut (Steckrand des Frontteils beginnt bei DB - LIP_H = 22)
ST_W    = 9.2;            // Kabelstein: halbe Breite aussen und in der Wand
ST_T    = 11.3;           // Kabelstein: halbe Breite der Zunge
ST_Z    = 24;             // Höhe von Zunge und Führungen
module key2d(c) {         // T-Profil in u/y, y = 0 an der Aussenfläche oben, c = Spiel
    translate([-1.5 - c, -11.4]) square([3 + 2*c, 5]);
    translate([-3 - c, -13.2 - c]) square([6 + 2*c, 2 + 2*c]);
}
module kabelleiste() {
    difference() {
        union() {
            intersection() {
                union() {
                    linear_extrude(SL_TOP) ring(W, H, R, W - 2*WALL, H - 2*WALL, R - WALL);
                    for (x = GLAND_X) translate([x, H, GLAND_Z]) gland_boss_top();
                }
                translate([-W/2, H - GLAND_T_L + SL_CL, FLOOR]) cube([W, GLAND_T_L, DB]);
            }
            for (u = KEY_U) translate([u, H, FLOOR]) linear_extrude(KEY_Z - FLOOR) key2d(0);
        }
        for (x = GLAND_X) translate([x, H, GLAND_Z]) gland_cut_top();
    }
}
module stein2d(c, dy = 0) {   // Profil in u/y: Aussenteil, Zunge, Wandteil
    translate([GLAND_B_X, 0]) {
        translate([-ST_W - c, -GLAND_B_BOSS - dy]) square([2*(ST_W + c), GLAND_B_BOSS + WALL + 2*dy]);
        translate([-ST_T - c, -2.8 - c]) square([2*(ST_T + c), 2.6 + 2*c]);
    }
}
module kabelstein() {
    difference() {
        intersection() {
            union() {
                translate([0, 0, FLOOR]) linear_extrude(ST_Z - FLOOR) stein2d(0);
                translate([GLAND_B_X - ST_W, 0, FLOOR]) cube([2*ST_W, WALL, SL_TOP - FLOOR]);
            }
            translate([-W, -20, 0]) cube([2*W, 20 + WALL, DB]);
        }
        translate([GLAND_B_X, -GLAND_B_BOSS - 0.01, GLAND_B_Z]) rotate([-90, 0, 0]) m12_cut(GLAND_B_BOSS + WALL + 1, GLAND_TH);
    }
}

module tray() {
    difference() {
        union() {
            linear_extrude(FLOOR) rrH(W, H, R);
            linear_extrude(DB) ring(W, H, R, W - 2*WALL, H - 2*WALL, R - WALL);
            for (p = PCB_HOLES) translate(concat(pcb_uv(p), [0])) cylinder(d = 7, h = FLOOR + STANDOFF);
            // Führungen für die Kabelleiste oben (T-Nut) und den Kabelstein unten
            for (u = KEY_U) translate([u - 5.2, H - 15.4, 0]) cube([10.4, 6.4, KEY_Z]);
            translate([GLAND_B_X - 14.5, -GLAND_B_BOSS, 0]) cube([29, GLAND_B_BOSS + 0.01, ST_Z]);
        }
        // Aussparung oben über die ganze Breite, T-Nuten
        translate([-W, H - GLAND_T_L, FLOOR]) cube([2*W, W, DB]);
        for (u = KEY_U) translate([u, H, FLOOR]) linear_extrude(DB) key2d(SL_CL);
        // Aussparung unten
        translate([0, 0, FLOOR]) linear_extrude(DB) stein2d(SL_CL, 0.01);
        // Platine: M3 × 8 (Bohrung 6,7 mm tief, 1,3 mm Rückwand bleibt)
        for (p = PCB_HOLES) translate(concat(pcb_uv(p), [FLOOR + STANDOFF - INSERT_HOLE])) cylinder(d = INSERT_D, h = INSERT_HOLE + 1);
        // USB-C unten (Service)
        translate([PCB_U0 + USB_Y, -1, USB_Z]) rotate([-90, 0, 0]) linear_extrude(WALL + 1.5) usb_window();
        // WLAN-Antenne: Bohrung für RP-SMA-Einbaubuchse (linke Seitenwand)
        translate([-W/2 - 1, ANT_Y, ANT_Z]) rotate([0, 90, 0]) linear_extrude(WALL + 2) intersection() {
            circle(d = ANT_HOLE);
            if (ANT_FLAT > 0) translate([-ANT_HOLE/2, -ANT_FLAT/2]) square([ANT_HOLE, ANT_FLAT]);
        }
        translate([-W/2 - 0.01, ANT_Y, ANT_Z]) rotate([0, 90, 0]) cylinder(d = ANT_PAD, h = 0.4);
        // Lüftungsschlitze unten (links beim SHT40, Mitte und rechts allgemein; Platz für USB-C und Verschraubung)
        for (x = [for (a = [-43 : 4 : -35]) a, -9, for (b = [27 : 4 : 41]) b]) translate([x - 1, -1, 6]) cube([2, WALL + 2, 13]);
        // Schlüssellöcher für die Wandmontage
        for (y = [30, 150]) translate([0, y, 0]) keyhole();
        // Seitenschrauben M3 × 8 Zylinderkopf (Kopf liegt aussen auf) in die Gewindeeinsätze des Frontteils
        for (sx = [-1, 1]) for (sy = SIDE_SCREW_Y)
            translate([sx * (W/2 + 1), sy, DB - LIP_H/2]) rotate([0, 90, 0])
                cylinder(d = M3_CLEAR, h = 2*WALL + 4, center = true);
    }
}

// =====================================================================
//  KLEINTEILE
// =====================================================================
module diffusor() {
    linear_extrude(DIFF_T) ring(W - 2*GR_IN - 0.4, H - 2*GR_IN - 0.4, R - GR_IN,
                                W - 2*gr_inner + 0.4, H - 2*gr_inner + 0.4, max(1, R - gr_inner));
}

// Teststück: gleiche Breite wie der Diffusor, flache Seite = Sichtseite
module difftest() {
    for (i = [0 : len(DIFF_TEST) - 1])
        translate([i * 25, 0, 0]) cube([25.01, GR_W - 0.4, DIFF_TEST[i]]);
}

// Abdeckung für den USB-Ausschnitt: von aussen einstecken, Druck mit der Aussenseite nach unten
module usbdeckel() {
    linear_extrude(1.6) usb_window(USB_W + 3, USB_H + 3, 3.5);
    translate([0, (USB_H + 3)/2 - 1, 0]) linear_extrude(1.6) offset(1.5) square([5, 2.5], center = true);   // Lasche zum Herausziehen
    translate([0, 0, 1.59]) linear_extrude(3.2) difference() { usb_window(USB_W - 0.3, USB_H - 0.3, 2.85); usb_window(USB_W - 3.1, USB_H - 3.1, 1.5); }
}

// Teststück Verschraubungen, Sparversion: 3 dünne Gewinderinge im Einbauabstand 19 mm auf einem Steg.
// Stege oben auf dem Ring 1/2/3 = GLAND_TH_TEST. Einschrauben von der angefasten Seite.
module gewindetest() {
    RD = 14.8; RL = 5.5; zc = RD/2;
    difference() {
        union() {
            translate([-5, -RL, 0]) cube([19 * (len(GLAND_TH_TEST) - 1) + 10, RL, 0.6]);
            for (i = [0 : len(GLAND_TH_TEST) - 1]) translate([19 * i, 0, zc]) {
                rotate([90, 0, 0]) cylinder(d = RD, h = RL);
                translate([-4.5, -RL, -zc]) cube([9, RL, 2]);
                for (k = [0 : i]) translate([(k - i/2) * 2.2 - 0.5, -RL, zc - 1]) cube([1, RL, 1.8]);
            }
        }
        for (i = [0 : len(GLAND_TH_TEST) - 1]) translate([19 * i, 0.01, zc]) rotate([90, 0, 0]) m12_cut(RL + 1, GLAND_TH_TEST[i]);
    }
}

// Schalterplatte in Einbaulage: z = 0 Rückseite, z = PLATE_T Vorderseite (Schalter von vorne einrasten),
// Lichtschächte ragen von der Rückseite SHAFT_L nach hinten zur Platine.
module platte_einbau() {
    difference() {
        union() {
            translate([plate_c[0], plate_c[1], 0]) linear_extrude(PLATE_T) rr(plate_w, plate_h, 3);
            for (s = shaft_pos) translate([s[0] - shaft_cut(s)/2, s[1], -SHAFT_L]) linear_extrude(SHAFT_L + 0.01)
                square([SHAFT_IN[0] - shaft_cut(s) + 2*SHAFT_WALL, SHAFT_IN[1] + 2*SHAFT_WALL], center = true);
        }
        for (p = btn_pos) translate([p[0], p[1], -1]) linear_extrude(PLATE_T + 2) square([MX_HOLE, MX_HOLE], center = true);
        for (b = plate_bosses) translate([b[0], b[1], -1]) cylinder(d = M3_CLEAR, h = PLATE_T + 2);
        translate([light_c[0], light_c[1], -1]) cylinder(d = 5, h = PLATE_T + 2);
        // Lichtfenster + Schacht (durchgehend)
        for (s = shaft_pos) translate([s[0] - shaft_cut(s)/2, s[1], -SHAFT_L - 1]) linear_extrude(SHAFT_L + PLATE_T + 2)
            square([SHAFT_IN[0] - shaft_cut(s), SHAFT_IN[1]], center = true);
    }
}
// Druckorientierung: Vorderseite auf dem Bett, Schächte zeigen nach oben (ohne Stützen)
module platte() { translate([0, 0, PLATE_T]) mirror([0, 0, 1]) platte_einbau(); }

module icon(k) {
    if (k == 0) polygon([[0, 3.6], [4, -2.6], [-4, -2.6]]);                 // Tor auf
    if (k == 1) polygon([[0, -3.6], [4, 2.6], [-4, 2.6]]);                  // Tor zu
    if (k == 2) square([6, 6], center = true);                               // Stopp
    if (k == 3) { translate([0, 1]) difference() { circle(d = 6.4); circle(d = 4); }   // Licht
                  translate([-1.6, -4.2]) square([3.2, 1.2]); translate([-1.2, -5.6]) square([2.4, 0.9]); }
}
// Kappe, Oberseite unten (so drucken); Symbol SYM_T tief vertieft (einfarbig) oder mit
// Einlage "symbole" in einer zweiten Farbe gefüllt (AMS)
module kappe(k) {
    sk_long = (PLATE_Z - STEM_TOP + CAP_TOP_T) * -1;   // nur informativ
    difference() {
        union() {
            linear_extrude(CAP_TOP_T) rr(CAP_W, CAP_H, 1.2);
            // Führungsschürzen an den Schmalseiten (gleiten in der Hülse)
            for (sx = [-1, 1]) translate([sx * (CAP_W/2 - 0.6), 0, CAP_TOP_T + 2]) cube([1.2, CAP_H - 2, 4], center = true);
            // kurze Schürze rundum
            translate([0, 0, CAP_TOP_T - 0.01]) linear_extrude(1.0) difference() { rr(CAP_W, CAP_H, 1.2); rr(CAP_W - 2.4, CAP_H - 2.4, 0.5); }
            // MX-Aufnahme
            translate([0, 0, CAP_TOP_T - 0.01]) cylinder(d = 5.6, h = 3.8);
        }
        translate([0, 0, CAP_TOP_T + 0.01]) linear_extrude(4) { square([4.2, 1.35], center = true); square([1.35, 4.2], center = true); }
        translate([0, 0, -0.01]) linear_extrude(SYM_T + 0.01) mirror([1, 0]) icon(k);
    }
}
function kappe_pos(k) = [(k % 2) * 32, floor(k / 2) * 20, 0];
module kappen()  { for (k = [0 : 3]) translate(kappe_pos(k)) kappe(k); }
// Symbol-Einlagen, passgenau zu kappen() – im Slicer als Teil desselben Objekts in Schwarz/Grau
module symbole() { for (k = [0 : 3]) translate(kappe_pos(k)) linear_extrude(SYM_T) mirror([1, 0]) icon(k); }

// =====================================================================
//  TESTTEIL – Passungen prüfen, bevor die grossen Teile gedruckt werden (ca. 20 min)
//  links:  MX-Ausschnitt in 1,5 mm (Schalter muss einrasten)
//  Mitte:  Tastenöffnung + Führungshülse (Kappe "testkappe" muss leicht gleiten)
//  rechts: Dom für M3-Gewindeeinsatz (Platine), Dom mit Einsatz wie an der Schalterplatte, Wand mit Loch für die
//          M12-Kabelverschraubung und die RP-SMA-Antennenbuchse
// =====================================================================
// Sparversion (TEST_SPAR = true): Fenster in der Grundplatte, wo nichts geprüft wird, und eine
// dünnere Führungshülse (1,2 statt 1,6 mm – geprüft wird nur das Innenmass). Unverändert bleiben
// alles, was gemessen wird: 1,5 mm um den MX-Ausschnitt, Innenmass der Führung, Dome, Wand 2,5 mm.
TEST_SPAR = true;
TEST_SLEEVE_T = TEST_SPAR ? 1.2 : SLEEVE_T;
TEST_WIN = [[-51, 8, 12.5, 16.5], [-51, 8, -16.5, -12.5], [26, 51, -10.5, 16.5]];   // [x0, x1, y0, y1]
module testteil() {
    TW = 110; TH = 40;
    tsw = CAP_W + 2*CAP_CLR + 2*TEST_SLEEVE_T;
    tsh = CAP_H + 2*CAP_CLR + 2*TEST_SLEEVE_T;
    difference() {
        union() {
            linear_extrude(PLATE_T) difference() {
                rr(TW, TH, 3);
                if (TEST_SPAR) for (w = TEST_WIN)
                    translate([(w[0] + w[1]) / 2, (w[2] + w[3]) / 2]) rr(w[1] - w[0], w[3] - w[2], 1.5);
            }
            translate([-8, 0, PLATE_T - 0.01]) linear_extrude(PLATE_Z - FRONT_T) difference() {
                rr(tsw, tsh, 1.5); rr(CAP_W + 2*CAP_CLR, CAP_H + 2*CAP_CLR, 1);
            }
            translate([17, 9, 0])  cylinder(d = 7, h = FLOOR + STANDOFF);
            translate([17, -9, 0]) cylinder(d = INSERT_BOSS, h = PLATE_Z - FRONT_T);
            translate([24, -TH/2, 0]) cube([28, WALL, 22]);
        }
        translate([-38, 0, -1]) linear_extrude(PLATE_T + 2) square([MX_HOLE, MX_HOLE], center = true);
        translate([-8, 0, -1]) linear_extrude(PLATE_T + 2) rr(CAP_W + 2*CAP_CLR, CAP_H + 2*CAP_CLR, 1);
        translate([17, 9, FLOOR + STANDOFF - INSERT_L]) cylinder(d = INSERT_D, h = INSERT_L + 1);
        translate([17, -9, PLATE_Z - FRONT_T - INSERT_HOLE]) cylinder(d = INSERT_D, h = INSERT_HOLE + 1);
        translate([32, -TH/2 - 1, 12]) rotate([-90, 0, 0]) cylinder(d = GLAND_D, h = WALL + 2);
        translate([45, -TH/2 - 1, 12]) rotate([-90, 0, 0]) cylinder(d = ANT_HOLE, h = WALL + 2);
    }
}

// =====================================================================
//  VORSCHAU
// =====================================================================
module assembly() {
    // Frontteil: Front nach vorne (−z), Unterteil dahinter
    color("#3a3d42") translate([0, 0, D]) rotate([0, 180, 0]) front();   // gedreht, nicht gespiegelt: Seiten wie in echt
    color("#2f3236") tray();
    color("#4a5a6a") { kabelleiste(); kabelstein(); }
    // Kabelverschraubungen (Vorschau): 4 oben, 1 unten
    color("#1c1d1f") {
        for (x = GLAND_X) translate([x, H, GLAND_Z]) rotate([-90, 0, 0]) { cylinder(d = 15, h = 5, $fn = 6); cylinder(d1 = 13, d2 = 10, h = 14); }
        translate([GLAND_B_X, -GLAND_B_BOSS, GLAND_B_Z]) rotate([90, 0, 0]) { cylinder(d = 15, h = 5, $fn = 6); cylinder(d1 = 13, d2 = 10, h = 14); }
    }
    color("#f2f2f2", 0.85) translate([0, 0, D - DIFF_T]) diffusor();
    // Display
    color("#0b0d10") translate([mod_c[0] - MOD_W/2, mod_c[1] - MOD_H/2, D - FRONT_T - MOD_T]) cube([MOD_W, MOD_H, MOD_T]);
    color("#1b4fa0") translate([-act_c[0] - ACT_W/2, act_c[1] - ACT_H/2, D - FRONT_T - 0.3]) cube([ACT_W, ACT_H, 0.3]);
    // Platine (Platzhalter) im Unterteil mit den 4 Taster-LEDs unter den Lichtschächten
    color("#1f7a3a") translate([PCB_U0, PCB_V0, FLOOR + STANDOFF]) cube([80, 110, PCB_T]);
    color("#ffffff") for (s = shaft_pos) translate([s[0], s[1], FLOOR + STANDOFF + PCB_T + 0.45]) cube([2, 2.2, 0.9], center = true);
    // WLAN-Antenne (RP-SMA, Knickgelenk nach oben gedreht) + Pigtail-Buchse
    color("#c9a227") translate([-W/2 - 4, ANT_Y, ANT_Z]) rotate([0, 90, 0]) cylinder(d = 8, h = 4 + WALL + 8, $fn = 6);
    color("#202225") {
        translate([-W/2 - 14, ANT_Y, ANT_Z]) rotate([0, 90, 0]) cylinder(d = 9, h = 10);
        translate([-W/2 - 14, ANT_Y, ANT_Z]) sphere(d = 9);
        translate([-W/2 - 14, ANT_Y, ANT_Z]) rotate([-90, 0, 0]) cylinder(d1 = 9, d2 = 8, h = 105);
    }
    // Schalterplatte + Kappen
    color("#888") translate([0, 0, D - PLATE_Z - PLATE_T]) platte_einbau();
    cols = ["#22dd55", "#3b82f6", "#ff3030", "#ffd9a0"];
    for (i = [0 : 3]) color(cols[i], 0.9)
        translate([btn_pos[i][0], btn_pos[i][1], D + (STEM_TOP - PLATE_Z) + CAP_TOP_T]) mirror([0, 0, 1]) kappe(i);
}

if (PART == "front")    front();
if (PART == "tray")     tray();
if (PART == "kabelleiste") translate([0, 0, -FLOOR]) kabelleiste();
if (PART == "kabelstein")  translate([0, 0, -FLOOR]) kabelstein();
if (PART == "diffusor") diffusor();
if (PART == "difftest") difftest();
if (PART == "platte")   platte();
if (PART == "usbdeckel") usbdeckel();
if (PART == "gewindetest") gewindetest();
if (PART == "kappen")   kappen();
if (PART == "symbole")  symbole();
if (PART == "test")     testteil();
if (PART == "testkappe") kappe(0);
if (PART == "testsymbol") linear_extrude(SYM_T) mirror([1, 0]) icon(0);
if (PART == "assembly") assembly();
