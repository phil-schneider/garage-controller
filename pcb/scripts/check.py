#!/usr/bin/python3
"""Prüft Überlappungen der Courtyards und Teile ausserhalb der Platine."""
import pcbnew, sys, itertools
b = pcbnew.LoadBoard(sys.argv[1])
W, H = 110, 80
boxes = {}
for fp in b.GetFootprints():
    bb = fp.GetCourtyard(pcbnew.F_CrtYd).BBox() if not fp.GetCourtyard(pcbnew.F_CrtYd).IsEmpty() else fp.GetBoundingBox(False, False)
    x1, y1 = pcbnew.ToMM(bb.GetX()), pcbnew.ToMM(bb.GetY())
    x2, y2 = x1 + pcbnew.ToMM(bb.GetWidth()), y1 + pcbnew.ToMM(bb.GetHeight())
    if fp.GetReference() == "U1":
        cx, cy = pcbnew.ToMM(fp.GetPosition().x), pcbnew.ToMM(fp.GetPosition().y)
        if str(fp.GetFPID().GetLibItemName()).endswith("1U"):   # U.FL-Variante, 18 x 19,2 mm
            boxes["U1"] = (cx - 9.1, cy - 9.7, cx + 9.1, cy + 9.7)
        else:                                                    # PCB-Antenne, 18 x 25,5 mm
            boxes["U1"] = (cx - 9.1, cy - 12.8, cx + 9.1, cy + 12.8)
            boxes["U1_KEEPOUT"] = (cx - 24, cy - 28, cx + 24, cy - 6.3)
        continue
    boxes[fp.GetReference()] = (x1, y1, x2, y2)
    if x1 < -0.01 or y1 < -0.01 or x2 > W + 0.01 or y2 > H + 0.01:
        print(f"AUSSERHALB {fp.GetReference()}: {x1:.1f},{y1:.1f} - {x2:.1f},{y2:.1f}")
bad = 0
for a, c in itertools.combinations(boxes, 2):
    A, B = boxes[a], boxes[c]
    if A[0] < B[2] and B[0] < A[2] and A[1] < B[3] and B[1] < A[3]:
        print(f"UEBERLAPP {a} ({A[0]:.1f},{A[1]:.1f},{A[2]:.1f},{A[3]:.1f}) <-> {c} ({B[0]:.1f},{B[1]:.1f},{B[2]:.1f},{B[3]:.1f})")
        bad += 1
if len(sys.argv) > 2:
    for r in sys.argv[2:]:
        print(r, ["%.1f" % v for v in boxes[r]])
print("Überlappungen:", bad)
