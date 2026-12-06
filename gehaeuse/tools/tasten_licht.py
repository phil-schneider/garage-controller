#!/usr/bin/env python3
"""Schnittbild Tastenbeleuchtung (v1.2): LED auf der Hauptplatine -> Lichtschacht -> Kammer -> Kappe.
Masse aus garage-gehaeuse.scad (rechte Taste der oberen Reihe, Schnitt durch die Schachtmitte).
Aufruf: python3 tools/tasten_licht.py tasten-licht.png"""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch

D, FRONT_T, PLATE_Z, PLATE_T, STEM_TOP = 42, 3, 10.6, 1.5, 11.6
FLOOR, STANDOFF, PCB_T, GAP = 3, 5, 1.6, 2.0
BTN, CAP_W, CAP_CLR, SLEEVE_T = 17, 26, 0.4, 1.6
LED_U, SH_IN, SH_W = 27.6, 4.0, 1.0
pcb_top = FLOOR + STANDOFF + PCB_T
plate_b = D - PLATE_Z - PLATE_T
plate_t = D - PLATE_Z
sh_bot = pcb_top + GAP
cap_u = (BTN - CAP_W / 2, BTN + CAP_W / 2)
sl_in = (BTN - CAP_W / 2 - CAP_CLR, BTN + CAP_W / 2 + CAP_CLR)

DARK, PLATE, CAP, PCB, SW = "#3a3d42", "#55595f", "#f3efe6", "#1f7a3a", "#c9c9c9"
fig, ax = plt.subplots(figsize=(10, 7.2), dpi=150)
R = lambda x1, z1, x2, z2, c, **k: ax.add_patch(Rectangle((x1, z1), x2 - x1, z2 - z1, fc=c, ec="none", **k))
# Unterteil-Rückwand + Platine + LED
R(-2, 0, 44, FLOOR, DARK)
R(-2, FLOOR + STANDOFF, 44, pcb_top, PCB)
ax.add_patch(Rectangle((LED_U - 1, pcb_top), 2, 0.85, fc="#fff4c2", ec="#222", lw=0.8, zorder=8))
# Frontplatte mit Tastenöffnung
R(-2, D - FRONT_T, sl_in[0], D, DARK); R(sl_in[1], D - FRONT_T, 44, D, DARK)
# Führungshülsen
R(sl_in[0] - SLEEVE_T, plate_t, sl_in[0], D - FRONT_T, DARK); R(sl_in[1], plate_t, sl_in[1] + SLEEVE_T, D - FRONT_T, DARK)
# Schalterplatte mit Schalterausschnitt und Lichtfenster, Schacht
w1, w2 = LED_U - SH_IN / 2, LED_U + SH_IN / 2
R(-2, plate_b, BTN - 7, plate_t, PLATE); R(BTN + 7, plate_b, w1, plate_t, PLATE); R(w2, plate_b, 40, plate_t, PLATE)
R(w1 - SH_W, sh_bot, w1, plate_b, PLATE); R(w2, sh_bot, w2 + SH_W, plate_b, PLATE)
# MX-Schalter (vereinfacht)
R(BTN - 7, plate_b - 5, BTN + 7, plate_t, SW)
ax.add_patch(Polygon([(BTN - 7.8, plate_t), (BTN + 7.8, plate_t), (BTN + 5.8, plate_t + 6.4), (BTN - 5.8, plate_t + 6.4)], fc=SW, ec="none"))
R(BTN - 2, plate_t + 6.4, BTN + 2, plate_t + STEM_TOP, "#a0703c")
# Kappe (transluzent)
ct = D + (STEM_TOP - PLATE_Z)
kw = dict(alpha=0.95, zorder=4)
R(cap_u[0], ct, cap_u[1], ct + 2.5, CAP, **kw)
R(cap_u[0], ct - 4, cap_u[0] + 1.2, ct, CAP, **kw); R(cap_u[1] - 1.2, ct - 4, cap_u[1], ct, CAP, **kw)
R(BTN - 2.8, ct - 3.8, BTN + 2.8, ct, CAP, **kw)
R(BTN - 3, ct + 2.5 - 0.8, BTN + 3, ct + 2.5, "#222", zorder=6)   # Symbol
# Licht
for x0, x1, z1 in [(LED_U, LED_U, plate_t + 2), (LED_U, BTN + 9, ct - 0.3), (LED_U, LED_U + 1.6, ct - 0.3), (LED_U, BTN + 5, plate_t + 5.5)]:
    ax.add_patch(FancyArrowPatch((x0, pcb_top + 1), (x1, z1), arrowstyle="-|>", mutation_scale=12, color="#f5b800", lw=1.6, zorder=7))
ax.add_patch(Rectangle((cap_u[0] + 0.2, ct + 0.1), CAP_W - 0.4, 2.3, fc="#ffd84d", alpha=0.35, ec="none", zorder=5))

def lab(txt, xy, xyt):
    ax.annotate(txt, xy=xy, xytext=xyt, fontsize=10, va="center", arrowprops=dict(arrowstyle="-", color="#555", lw=0.8))
lab("Hauptplatine", (6, pcb_top - 0.8), (-12, 6))
lab("WS2812B-2020 (D10–D13)", (LED_U, pcb_top + 0.4), (33, 4.5))
lab(f"{GAP:.0f} mm Luft (flache SMD-Teile)", (LED_U + 2.6, pcb_top + 1), (33, 13))
lab("Lichtschacht an der Schalterplatte\ninnen 4 × 7 mm, 18 mm lang", (w2 + SH_W, 20), (33, 21))
lab("Schalterplatte 1,5 mm (deckend)\nmit Lichtfenster", (36, plate_b + 0.7), (33, 27.5))
lab("Führungshülse (deckend)\n= Lichtkammer", (sl_in[1] + 0.8, 35), (36, 35.5))
lab("Kappe transluzent,\nSymbol dunkel eingelegt", (cap_u[1] - 2, ct + 1.2), (33, 48))
lab("MX-Schalter\n(rastet in die Platte ein,\nDrähte an J15)", (BTN - 7, plate_b - 2), (-14, 22))
lab("Front", (-1, D - 1.5), (-12, 40))
lab("Unterteil (Wandseite)", (2, 1.5), (-14, 1.5))
ax.set_xlim(-15, 52); ax.set_ylim(-1, 50); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("Tastenbeleuchtung ab v1.2 – Schnitt durch eine Taste (Front oben)", fontsize=12)
fig.tight_layout()
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "tasten-licht.png", facecolor="white")
