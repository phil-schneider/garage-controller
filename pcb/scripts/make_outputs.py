#!/usr/bin/python3
"""Fertigungsdaten aus der gerouteten Platine: Gerber/Drill-ZIP, JLCPCB-BOM/CPL, Stückliste, Vorschau."""
import json, csv, subprocess, os, zipfile, sys, collections

PCB = sys.argv[1] if len(sys.argv) > 1 else "garage_routed.kicad_pcb"
ZIP = sys.argv[2] if len(sys.argv) > 2 else "garage-controller-v1.1-gerber.zip"
OUT = "out"
os.makedirs(f"{OUT}/gerber", exist_ok=True)
parts = json.load(open("parts.json"))

# ---- Gerber + Bohrdaten (JLCPCB-Einstellungen)
subprocess.run(["kicad-cli", "pcb", "export", "gerbers", "--no-x2", "--subtract-soldermask",
                "--use-drill-file-origin", "-l",
                "F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts",
                "-o", f"{OUT}/gerber/", PCB], check=True)
subprocess.run(["kicad-cli", "pcb", "export", "drill", "--format", "excellon",
                "--excellon-separate-th", "--generate-map", "--map-format", "gerberx2",
                "-o", f"{OUT}/gerber/", PCB], check=True)
with zipfile.ZipFile(f"{OUT}/{ZIP}", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(f"{OUT}/gerber")):
        z.write(f"{OUT}/gerber/{f}", f)

# ---- BOM / CPL (nur SMD) + komplette Stückliste
def fpname(p):
    return p["footprint"].split(":")[1]
smd = [p for p in parts if p["smd"]]
tht = [p for p in parts if not p["smd"]]
groups = collections.OrderedDict()
for p in smd:
    groups.setdefault((p["value"], fpname(p), p["lcsc"]), []).append(p)
with open(f"{OUT}/JLCPCB_BOM.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Comment", "Designator", "Footprint", "LCSC Part #"])
    for (val, fp, lc), ps in groups.items():
        w.writerow([val, ",".join(sorted(p["ref"] for p in ps)), fp, lc])
# Drehkorrektur KiCad -> JLCPCB (Oberseite), in der JLC-Bestückungsvorschau geprüft am 01.12.2026
JLC_ROT = {"SOT-23": 180, "SOT-23-5": 180, "SOT-23-6": 270, "SOT-223-3_TabPin2": 180,
           "TSSOP-24_4.4x7.8mm_P0.65mm": 270}
with open(f"{OUT}/JLCPCB_CPL.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Designator", "Mid X", "Mid Y", "Layer", "Rotation"])
    for p in smd:
        corr = 0 if p.get("bottom") else JLC_ROT.get(fpname(p), 0)
        w.writerow([p["ref"], f"{p['x']:.3f}mm", f"{-p['y']:.3f}mm", "Bottom" if p.get("bottom") else "Top", (p["rot"] + corr) % 360])
tg = collections.OrderedDict()
for p in tht:
    tg.setdefault((p["value"], fpname(p), p["lcsc"], p["note"]), []).append(p)
with open(f"{OUT}/Stueckliste_komplett.csv", "w", newline="") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["Bestückung", "Wert", "Referenzen", "Anzahl", "Footprint", "LCSC (prüfen)", "Hinweis"])
    for (val, fp, lc), ps in groups.items():
        w.writerow(["JLCPCB (SMD)", val, ",".join(sorted(p["ref"] for p in ps)), len(ps), fp, lc,
                    ps[0]["note"]])
    for (val, fp, lc, note), ps in tg.items():
        w.writerow(["selbst löten (THT)", val, ",".join(sorted(p["ref"] for p in ps)), len(ps), fp, lc, note])

# ---- Vorschau
for side, layers in (("top", "F.Cu,F.SilkS,F.Mask,Edge.Cuts"), ("bottom", "B.Cu,B.SilkS,B.Mask,Edge.Cuts")):
    args = ["kicad-cli", "pcb", "export", "svg", "--layers", layers, "--page-size-mode", "2",
            "--exclude-drawing-sheet", "-o", f"{OUT}/{side}.svg", PCB]
    if side == "bottom":
        args.insert(-1, "--mirror")
    subprocess.run(args, check=True, capture_output=True)
    subprocess.run(["rsvg-convert", "-w", "1800", "-b", "white", f"{OUT}/{side}.svg", "-o",
                    f"{OUT}/{side}.png"], check=True)
    os.remove(f"{OUT}/{side}.svg")
print("fertig:", sorted(os.listdir(OUT)))
