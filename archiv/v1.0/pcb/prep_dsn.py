#!/usr/bin/python3
"""Netzklassen setzen und Specctra-DSN für Freerouting exportieren."""
import pcbnew, sys
src, dsn = sys.argv[1], sys.argv[2]
b = pcbnew.LoadBoard(src)
ds = b.GetDesignSettings()
ns = ds.m_NetSettings

def cls(name, w, clr, via, drill):
    nc = pcbnew.NETCLASS(name)
    nc.SetTrackWidth(pcbnew.FromMM(w)); nc.SetClearance(pcbnew.FromMM(clr))
    nc.SetViaDiameter(pcbnew.FromMM(via)); nc.SetViaDrill(pcbnew.FromMM(drill))
    ns.m_NetClasses[name] = nc
    return nc

d = ns.m_DefaultNetClass
d.SetTrackWidth(pcbnew.FromMM(0.25)); d.SetClearance(pcbnew.FromMM(0.22))
d.SetViaDiameter(pcbnew.FromMM(0.6)); d.SetViaDrill(pcbnew.FromMM(0.3))
cls("P12", 1.5, 0.3, 1.0, 0.5)
cls("P5", 0.8, 0.25, 0.8, 0.4)
cls("P3", 0.5, 0.2, 0.6, 0.3)
cls("FIELD", 0.4, 0.3, 0.8, 0.4)  # Feldverdrahtung (Relaiskontakte, Blink)
import fnmatch
ASSIGN = {"P12": ["VIN_RAW", "VIN_F", "+12V", "+12V_LED", "+12V_LED2"],
          "P5": ["+5V", "GND", "VBUS", "SW", "LED_DOUT", "LED2_DOUT"],
          "P3": ["+3V3", "REL1_COIL", "REL2_COIL", "REL3_COIL", "BUZ_N"],
          "FIELD": ["IMP_*", "STOP_*", "AUX_*", "BLK_*", "OPTO_A"]}
classes = {k: ns.m_NetClasses[k] for k in ASSIGN}
for name, n in b.GetNetsByName().items():
    name = str(name)
    for k, pats in ASSIGN.items():
        if any(fnmatch.fnmatchcase(name, p) for p in pats):
            n.SetNetClass(classes[k])
ds.m_MinThroughDrill = pcbnew.FromMM(0.3)
pcbnew.SaveBoard(src, b)
ok = pcbnew.ExportSpecctraDSN(b, dsn)
print("DSN", ok)
