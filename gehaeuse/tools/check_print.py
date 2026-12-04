#!/usr/bin/env python3
"""Druckbarkeits-Check für STL-Dateien (in Druckorientierung, Bett = z 0).

Prüft je Datei: Abmessungen, wasserdicht, Anzahl Körper, schwebende Körper
(Körper, die nicht auf dem Bett stehen), und Überhänge: nach unten zeigende
Flächen über dem Bett, flacher als 45° (Brücken bis BRIDGE mm gelten als ok).

Aufruf: python3 check_print.py teil1.stl [teil2.stl ...]
"""
import sys
import numpy as np
import trimesh

BED = 256.0          # Bambu Lab P2S: 256 × 256 × 256 mm
MAX_ANGLE = 45.0     # Überhang ab hier (Grad gegen die Senkrechte)
BRIDGE = 12.0        # Brücken bis zu dieser Spannweite gelten als druckbar


def overhang_clusters(m):
    n = m.face_normals
    c = m.triangles_center
    lim = -np.cos(np.radians(90 - MAX_ANGLE))          # nz < -sin(45°)
    sel = np.where((n[:, 2] < lim) & (c[:, 2] > 0.3))[0]
    if len(sel) == 0:
        return []
    sub = m.submesh([sel], append=True)
    out = []
    for part in sub.split(only_watertight=False):
        ext = part.bounds[1] - part.bounds[0]
        span = min(ext[0], ext[1])                      # kürzere Seite ~ Brückenweite
        out.append((part.area, span, part.bounds[0][2], part.bounds.mean(axis=0)))
    return out


def check(path):
    m = trimesh.load(path, force="mesh")
    b = m.bounds
    ext = b[1] - b[0]
    print(f"\n== {path}")
    print(f"   Grösse {ext[0]:.1f} × {ext[1]:.1f} × {ext[2]:.1f} mm, "
          f"wasserdicht={m.is_watertight}, Volumen {m.volume/1000:.1f} cm³")
    ok = True
    if max(ext[0], ext[1]) > BED or ext[2] > BED:
        print("   !! passt nicht auf das P2S-Bett"); ok = False
    if abs(b[0][2]) > 0.01:
        print(f"   !! liegt nicht auf z = 0 (z min = {b[0][2]:.2f})"); ok = False
    bodies = m.split(only_watertight=False)
    print(f"   Körper: {len(bodies)}")
    for i, k in enumerate(bodies):
        z0 = k.bounds[0][2]
        if z0 > 0.05:
            ctr = k.bounds.mean(axis=0)
            print(f"   !! Körper {i} schwebt: z min {z0:.2f}, Mitte {np.round(ctr, 1)}, "
                  f"Volumen {k.volume:.0f} mm³"); ok = False
    bad = [o for o in overhang_clusters(m) if o[1] > BRIDGE or o[0] > 400]
    for area, span, z, ctr in sorted(bad, key=lambda o: -o[0])[:12]:
        print(f"   ?  Überhang {area:6.0f} mm², Spannweite {span:5.1f} mm, ab z {z:5.1f}, "
              f"Mitte {np.round(ctr, 1)}")
    if ok and not bad:
        print("   OK")
    return ok


if __name__ == "__main__":
    res = [check(p) for p in sys.argv[1:]]
    sys.exit(0 if all(res) else 1)
