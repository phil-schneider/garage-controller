#!/bin/bash
set -e
cd "$(dirname "$0")"
/usr/bin/python3 gen_board.py garage.kicad_pcb
/usr/bin/python3 check.py garage.kicad_pcb | grep -E "UEBERLAPP|Überlapp" | grep -v KEEPOUT || true
/usr/bin/python3 prep_dsn.py garage.kicad_pcb garage.dsn
rm -f garage.ses
timeout 1500 xvfb-run -a java -jar ${FREEROUTING:-$HOME/tools/freerouting.jar} -de garage.dsn -do garage.ses -mp ${PASSES:-60} -mt 1 -oit ${OIT:-2} > /tmp/fr2.log 2>&1
/usr/bin/python3 finish.py garage.kicad_pcb garage.ses garage_routed.kicad_pcb 2>&1 | grep -v malloc
grep -E "Found" drc.rpt
grep -E "^\[" drc.rpt | sed 's/\].*/]/' | sort | uniq -c | sort -rn
