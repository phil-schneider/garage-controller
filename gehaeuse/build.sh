#!/usr/bin/env bash
# Erzeugt alle Druckdateien aus garage-gehaeuse.scad:
#   gehaeuse-*.stl                 einzelne Teile in Druckorientierung
#   garage-gehaeuse-P2S.3mf        Bambu-Studio-Projekt (5 Platten, PETG Matte Schwarz + PETG Translucent)
#   vorschau/platte-*.png          Plattenbilder (auch als Vorschau im 3MF)
#   garage-testdruck-P2S.3mf       Testdruck (Testteil + Schalterplatte PLA, Kappen PETG)
#   garage-kappen-PETG-P2S.3mf     nur die 4 Tastenkappen, alles PETG
#   garage-passrahmen-PLA-P2S.3mf  Passrahmen fürs Display (aus passrahmen.scad)
#   garage-front-PETG-P2S.3mf      nur das Frontteil, PETG Matte Schwarz
#   garage-diffusor-PETG-P2S.3mf   Teststück + LED-Abdeckung, PETG Translucent
#
# Voraussetzungen: OpenSCAD (2021.01 oder neuer), Python 3 mit numpy, trimesh, matplotlib
#   pip install numpy trimesh matplotlib
set -euo pipefail
cd "$(dirname "$0")"

PARTS="front tray diffusor difftest platte kappen symbole test testkappe testsymbol"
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

echo "Testdruck"
mkdir -p vorschau/testdruck
python3 tools/plate_previews_testdruck.py . vorschau/testdruck
python3 tools/make_3mf_testdruck.py . garage-testdruck-P2S.3mf vorschau/testdruck

echo "Tastenkappen PETG"
mkdir -p vorschau/kappen
python3 tools/plate_previews_kappen.py . vorschau/kappen
python3 tools/make_3mf_kappen.py . garage-kappen-PETG-P2S.3mf vorschau/kappen

echo "Passrahmen Display"
openscad -q -o gehaeuse-passrahmen.stl -D 'PART="rahmen"' passrahmen.scad
mkdir -p vorschau/passrahmen
python3 tools/plate_previews_passrahmen.py . vorschau/passrahmen
python3 tools/make_3mf_passrahmen.py . garage-passrahmen-PLA-P2S.3mf vorschau/passrahmen

echo "Frontteil PETG"
mkdir -p vorschau/front
python3 tools/plate_previews_front.py . vorschau/front
python3 tools/make_3mf_front.py . garage-front-PETG-P2S.3mf vorschau/front

echo "LED-Abdeckung PETG"
mkdir -p vorschau/diffusor
python3 tools/plate_previews_diffusor.py . vorschau/diffusor
python3 tools/make_3mf_diffusor.py . garage-diffusor-PETG-P2S.3mf vorschau/diffusor
