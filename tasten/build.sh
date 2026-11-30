#!/bin/bash
# Tasterplatine: generieren, autorouten (Freerouting), GND-Flächen + DRC.
# Nutzt prep_dsn.py / finish.py aus ../pcb/scripts.
set -e
cd "$(dirname "$0")"
S=../pcb/scripts
/usr/bin/python3 gen_tasten.py tasten.kicad_pcb
/usr/bin/python3 $S/prep_dsn.py tasten.kicad_pcb tasten.dsn
rm -f tasten.ses
timeout 900 xvfb-run -a java -jar ${FREEROUTING:-$HOME/tools/freerouting.jar} -de tasten.dsn -do tasten.ses -mp ${PASSES:-40} -mt 1 -oit ${OIT:-2} > /tmp/fr_tasten.log 2>&1
/usr/bin/python3 $S/finish.py tasten.kicad_pcb tasten.ses tasten_routed.kicad_pcb - 2>&1 | grep -v malloc
grep -E "Found" drc.rpt
grep -E "^\[" drc.rpt | sed 's/\].*/]/' | sort | uniq -c | sort -rn
