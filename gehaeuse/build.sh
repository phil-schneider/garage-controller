#!/usr/bin/env bash
# Erzeugt alle Druckdateien aus garage-gehaeuse.scad:
#   gehaeuse-*.stl                 einzelne Teile in Druckorientierung
#   garage-gehaeuse-P2S.3mf        Bambu-Studio-Projekt (5 Platten, Filamente zugeordnet)
#   vorschau/platte-*.png          Plattenbilder (auch als Vorschau im 3MF)
#   garage-testdruck-PLA-P2S.3mf   Testdruck in PLA (Testteil, Schalterplatte, Kappen)
#
# Voraussetzungen: OpenSCAD (2021.01 oder neuer), Python 3 mit numpy, trimesh, matplotlib
#   pip install numpy trimesh matplotlib
set -euo pipefail
cd "$(dirname "$0")"

PARTS="front tray diffusor platte kappen symbole klemme test testkappe testsymbol"
for p in $PARTS; do
  echo "STL: $p"
  openscad -q -o "gehaeuse-$p.stl" -D "PART=\"$p\"" garage-gehaeuse.scad &
done
wait

echo "Druckbarkeit prüfen"
python3 tools/check_print.py $(for p in $PARTS; do echo "gehaeuse-$p.stl"; done)

echo "Plattenbilder"
mkdir -p vorschau
python3 tools/plate_previews.py . vorschau

echo "Schnittbild Tastenbeleuchtung"
python3 tools/tasten_licht.py tasten-licht.png

echo "Bambu-Studio-Projekt"
python3 tools/make_3mf.py . garage-gehaeuse-P2S.3mf vorschau

echo "Testdruck PLA"
mkdir -p vorschau/testdruck-pla
python3 tools/plate_previews_test.py . vorschau/testdruck-pla
python3 tools/make_3mf_test_pla.py . garage-testdruck-PLA-P2S.3mf vorschau/testdruck-pla
