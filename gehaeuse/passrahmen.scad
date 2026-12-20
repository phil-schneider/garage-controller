// =====================================================================
//  Garage-Controller – Passrahmen für das 4"-Display (OpenSCAD)
//
//  Ausschnitt der späteren Frontplatte: Fenster für die Bildfläche und 4 Dome mit
//  Ruthex-Einsätzen M3 × 5,7, an die das Display von hinten mit M3 × 6 geschraubt wird.
//  Zweck: vor dem grossen Frontteil prüfen, ob das Bild genau im Fenster sitzt und das
//  Glas satt an der Platte anliegt. PLA genügt. Druck: Vorderseite nach unten.
//
//  Display-Masse am 20.12.2026 gemessen (Projekt-Doc claude/display-masse.md).
//  Koordinaten: u nach rechts ab linker Leiterplattenkante, v nach unten ab der
//  Kante mit der Stiftleiste (= oben im Gehäuse), beides von VORNE aufs Glas gesehen.
//  Weil z = 0 die Vorderseite ist, wird das Modell an x gespiegelt (Blick von vorne
//  = Blick von unten). Werte in mm.
// =====================================================================

$fn = 48;

// ---------------- Display (gemessen) ----------------
PCB_W   = 60.9;     // Leiterplatte Breite
PCB_H   = 108.1;    // Leiterplatte Höhe
PCB_T   = 1.6;      // Leiterplatte Dicke (Standard, nicht gemessen)
MOD_G   = 6.58;     // Glas vorne bis Rückseite Leiterplatte
GLASS_W = 60.9;     // Glas Breite (= Leiterplatte)
GLASS_H = 94.5;     // Glas Höhe
GLASS_V = 7.2;      // Leiterplattenkante oben -> Glaskante
ACT_W   = 55.7;     // Bildfläche Breite (Datenblatt 55,68, gemessen ~55,8)
ACT_H   = 83.5;     // Bildfläche Höhe   (Datenblatt 83,52, gemessen ~83,8)
ACT_U   = 2.2;      // linke Glaskante -> Bildfläche
ACT_V   = 8.5;      // obere Glaskante -> Bildfläche
HOLE_DU = 54.8;     // Lochabstand quer (Mitte–Mitte)
HOLE_DV = 102.2;    // Lochabstand längs (Mitte–Mitte)

// ---------------- Rahmen ----------------
// Sparversion (20.12.2026): Platte nur 1,2 mm statt 3 mm wie im Frontteil, schmaler Rand, keine Fase,
// Einsatzbohrung durchgehend. Die Lage von Fenster, Domen und Glas ist dieselbe wie im Frontteil.
FRONT_T  = 1.2;     // Platte (Frontteil: 3)
MARGIN   = 2;       // Rand um die Leiterplatte
WIN_CLR  = 0.5;     // Fenster grösser als die Bildfläche, je Seite
WIN_CH   = 0;       // Fase vorne am Fenster (Frontteil: 1)
GLASS_CLR = 0.3;    // Abstand Dom <-> Glaskante
INSERT_D = 4.0;  INSERT_L = 5.7;  INSERT_HOLE = INSERT_L + 1;
INSERT_BOSS = 7.5;
BOSS_H   = MOD_G - PCB_T;   // Innenseite Frontplatte bis Vorderseite Leiterplatte (Glas liegt an)

hole_u0 = (PCB_W - HOLE_DU) / 2;
hole_v0 = (PCB_H - HOLE_DV) / 2;
holes = [[hole_u0, hole_v0], [hole_u0 + HOLE_DU, hole_v0],
         [hole_u0, hole_v0 + HOLE_DV], [hole_u0 + HOLE_DU, hole_v0 + HOLE_DV]];
glass_v1 = GLASS_V + GLASS_H;   // Unterkante Glas
win = [GLASS_V*0 + ACT_U - WIN_CLR, GLASS_V + ACT_V - WIN_CLR,
       ACT_W + 2*WIN_CLR, ACT_H + 2*WIN_CLR];   // u, v, Breite, Höhe

// u/v -> x/y (y nach oben)
module at(u, v) translate([u, -v, 0]) children();
module rr(w, h, r) offset(r) offset(-r) square([w, h]);

module plate2d() translate([-MARGIN, -(PCB_H + MARGIN)]) rr(PCB_W + 2*MARGIN, PCB_H + 2*MARGIN, 2);
module window2d(grow = 0) translate([win[0] - grow, -(win[1] + win[3]) - grow]) square([win[2] + 2*grow, win[3] + 2*grow]);

module boss(h) {
    // Dom; zur Glasseite hin abgeflacht, falls er sonst ins Glas ragt
    v = h[1];
    difference() {
        at(h[0], v) cylinder(d = INSERT_BOSS, h = FRONT_T + BOSS_H);
        // Glasbereich (mit Spiel) freihalten
        at(-1, GLASS_V - GLASS_CLR) translate([0, -(GLASS_H + 2*GLASS_CLR), -1])
            cube([PCB_W + 2, GLASS_H + 2*GLASS_CLR, FRONT_T + BOSS_H + 2]);
    }
}

module passrahmen() {
    difference() {
        mirror([1, 0, 0]) rahmen_koerper();
        // Kennzeichnung im oberen Rand auf der Rückseite (Seite der Stiftleiste), von hinten lesbar
        translate([-PCB_W/2, -(GLASS_V + ACT_V/2), FRONT_T - 0.4])
            linear_extrude(1) text("OBEN / Stiftleiste", size = 2.6, halign = "center", valign = "center");
    }
}

module rahmen_koerper() {
    difference() {
        union() {
            linear_extrude(FRONT_T) plate2d();
            for (h = holes) boss(h);
        }
        // Fenster mit Fase vorne (z = 0 ist die Vorderseite = Druckbett)
        translate([0, 0, -1]) linear_extrude(FRONT_T + 2) window2d();
        // Sparversion: Platte über und unter dem Glas zwischen den Domen weglassen
        if (FRONT_T < 3) for (r = [[-MARGIN - 1, GLASS_V - 0.8], [glass_v1 + 0.8, PCB_H + MARGIN + 1]])
            at(hole_u0 + INSERT_BOSS/2 + 1, r[1]) translate([0, 0, -1])
                cube([HOLE_DU - INSERT_BOSS - 2, r[1] - r[0], FRONT_T + 2]);
        if (WIN_CH > 0) hull() {
            translate([0, 0, -0.01]) linear_extrude(0.01) window2d(WIN_CH);
            translate([0, 0, WIN_CH]) linear_extrude(0.01) window2d();
        }
        // Bohrungen für die Einsätze
        for (h = holes) at(h[0], h[1]) translate([0, 0, max(-1, FRONT_T + BOSS_H - INSERT_HOLE)])
            cylinder(d = INSERT_D, h = INSERT_HOLE + 2);   // bei 1,2 mm Platte durchgehend
    }
}

// Vorschau: Display als durchscheinender Block
module display_ghost() {
    z0 = FRONT_T;
    color("#1b4fa0", 0.5) at(ACT_U, GLASS_V + ACT_V) translate([0, -ACT_H, z0]) cube([ACT_W, ACT_H, 0.2]);
    color("#111", 0.35) at(0, GLASS_V) translate([0, -GLASS_H, z0]) cube([GLASS_W, GLASS_H, BOSS_H]);
    color("#2a6", 0.35) at(0, 0) translate([0, -PCB_H, z0 + BOSS_H]) cube([PCB_W, PCB_H, PCB_T]);
}

PART = "rahmen";
if (PART == "rahmen") passrahmen();
if (PART == "vorschau") { passrahmen(); mirror([1, 0, 0]) display_ghost(); }
