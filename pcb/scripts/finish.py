#!/usr/bin/python3
"""SES importieren, GND-Flächen, Beschriftung, speichern."""
import pcbnew, sys
src, ses, out = sys.argv[1:4]
b = pcbnew.LoadBoard(src)
import re
def sexp(txt):
    toks = re.findall(r'\(|\)|"[^"]*"|[^\s()]+', txt)
    def parse(i):
        lst = []
        while i < len(toks):
            t = toks[i]
            if t == "(":
                sub, i = parse(i + 1); lst.append(sub)
            elif t == ")":
                return lst, i + 1
            else:
                lst.append(t.strip('"')); i += 1
        return lst, i
    return parse(0)[0][0]
S = sexp(open(ses).read())
def find(node, key):
    for c in node:
        if isinstance(c, list) and c and c[0] == key:
            yield c
routes = next(find(S, "routes"))
U = lambda v: int(round(float(v) * 100))  # 0,1 um -> nm
LAYERS = {"F.Cu": pcbnew.F_Cu, "B.Cu": pcbnew.B_Cu}
ntr = nvia = 0
for netout in find(routes, "network_out"):
    for n in find(netout, "net"):
        net = b.FindNet(n[1])
        for w in find(n, "wire"):
            for path in find(w, "path"):
                layer, width = LAYERS[path[1]], U(path[2])
                pts = path[3:]
                xy = [(U(pts[i]), -U(pts[i + 1])) for i in range(0, len(pts), 2)]
                for (x1, y1), (x2, y2) in zip(xy, xy[1:]):
                    t = pcbnew.PCB_TRACK(b)
                    t.SetStart(pcbnew.VECTOR2I(x1, y1)); t.SetEnd(pcbnew.VECTOR2I(x2, y2))
                    t.SetWidth(width); t.SetLayer(layer); t.SetNet(net)
                    b.Add(t); ntr += 1
        for v in find(n, "via"):
            m = re.search(r"_(\d+):(\d+)_um", v[1])
            via = pcbnew.PCB_VIA(b)
            via.SetPosition(pcbnew.VECTOR2I(U(v[2]), -U(v[3])))
            via.SetWidth(int(m.group(1)) * 1000); via.SetDrill(int(m.group(2)) * 1000)
            via.SetNet(net); via.SetViaType(pcbnew.VIATYPE_THROUGH)
            via.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            b.Add(via); nvia += 1
print("Leiterbahnen", ntr, "Vias", nvia)
bb = b.GetBoardEdgesBoundingBox()
W, H = round(pcbnew.ToMM(bb.GetWidth()), 2), round(pcbnew.ToMM(bb.GetHeight()), 2)
u1 = b.FindFootprintByReference("U1")
has_esp = u1 is not None
# Nur das WROOM-1 hat eine Leiterplatten-Antenne mit Sperrfläche; das WROOM-1U (U.FL) nicht
pcb_antenna = has_esp and not str(u1.GetFPID().GetLibItemName()).endswith("1U")
LABEL = sys.argv[4] if len(sys.argv) > 4 else "GARAGE-CONTROLLER v1.2  ESP32-S3"

def zone(layer, netname, pts, prio=0):
    z = pcbnew.ZONE(b)
    z.SetLayer(layer)
    z.SetNet(b.FindNet(netname))
    z.SetAssignedPriority(prio)
    ol = z.Outline()
    ol.NewOutline()
    for x, y in pts:
        ol.Append(pcbnew.FromMM(x), pcbnew.FromMM(y))
    z.SetLocalClearance(pcbnew.FromMM(0.3))
    z.SetMinThickness(pcbnew.FromMM(0.25))
    z.SetThermalReliefGap(pcbnew.FromMM(0.4))
    z.SetThermalReliefSpokeWidth(pcbnew.FromMM(0.5))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THT_THERMAL)
    b.Add(z)
    return z

rect = [(0.3, 0.3), (W - 0.3, 0.3), (W - 0.3, H - 0.3), (0.3, H - 0.3)]
for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
    zone(layer, "GND", rect)

# Text
def text(s, x, y, size=1.2, layer=pcbnew.F_SilkS):
    t = pcbnew.PCB_TEXT(b)
    t.SetText(s)
    t.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(size), pcbnew.FromMM(size)))
    t.SetTextThickness(pcbnew.FromMM(size * 0.15))
    t.SetLayer(layer)
    b.Add(t)
if LABEL != "-":
    text(LABEL, 30, 46, 1.2, pcbnew.B_SilkS)

# GND-Stitching-Vias: Raster, nur wo kein fremdes Kupfer/Bohrung in der Nähe
gnd = b.FindNet("GND")
others = []
for fp in b.GetFootprints():
    for p in fp.Pads():
        others.append(p)
for t in b.GetTracks():
    if t.GetNetCode() != gnd.GetNetCode():
        others.append(t)
def free(x, y, r):
    pos = pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y))
    circ = pcbnew.SHAPE_CIRCLE(pos, pcbnew.FromMM(r))
    for it in others:
        for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
            if not it.IsOnLayer(layer):
                continue
            if it.GetEffectiveShape(layer).Collide(circ, pcbnew.FromMM(0.3)):
                return False
        if isinstance(it, pcbnew.PAD) and it.HasHole():
            if it.GetEffectiveHoleShape().Collide(circ, pcbnew.FromMM(0.4)):
                return False
    for t in b.GetTracks():
        if t.GetNetCode() == gnd.GetNetCode() and isinstance(t, pcbnew.PCB_VIA):
            if (t.GetPosition() - pos).EuclideanNorm() < pcbnew.FromMM(2.0):
                return False
    return True
stitch = 0
y = 2.0
while y < H - 1.5:
    x = 2.0
    while x < W - 1.5:
        in_antenna = pcb_antenna and 24 < x < 76 and y < 3.5
        if not in_antenna and free(x, y, 0.3):
            v = pcbnew.PCB_VIA(b)
            v.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
            v.SetWidth(pcbnew.FromMM(0.6)); v.SetDrill(pcbnew.FromMM(0.3))
            v.SetNet(gnd); v.SetViaType(pcbnew.VIATYPE_THROUGH)
            v.SetLayerPair(pcbnew.F_Cu, pcbnew.B_Cu)
            b.Add(v); stitch += 1
        x += 5.0
    y += 5.0
print("Stitching-Vias", stitch)

# Tasterplatine: die LED-Pads liegen bewusst 0,25 mm am Ausschnitt (Reverse-Mount)
if not has_esp:
    b.GetDesignSettings().m_CopperEdgeClearance = pcbnew.FromMM(0.2)

filler = pcbnew.ZONE_FILLER(b)
filler.Fill(b.Zones())
# Stitching-Vias entfernen, die nicht auf beiden Lagen in der gefüllten Fläche liegen
gz = [z for z in b.Zones() if z.GetNetname() == "GND" and not z.GetIsRuleArea()]
removed = 0
for t in list(b.GetTracks()):
    if isinstance(t, pcbnew.PCB_VIA) and t.GetNetname() == "GND" and t.GetWidth() == pcbnew.FromMM(0.6) \
            and pcbnew.ToMM(t.GetDrill()) == 0.3:
        pos = t.GetPosition()
        okF = any(z.GetFilledPolysList(pcbnew.F_Cu).Contains(pos) for z in gz if z.IsOnLayer(pcbnew.F_Cu))
        okB = any(z.GetFilledPolysList(pcbnew.B_Cu).Contains(pos) for z in gz if z.IsOnLayer(pcbnew.B_Cu))
        if not (okF and okB):
            b.Remove(t); removed += 1
print("entfernte Stitching-Vias", removed)
filler.Fill(b.Zones())
b.GetDesignSettings().m_NetSettings.m_DefaultNetClass.SetClearance(pcbnew.FromMM(0.2))
b.BuildConnectivity()
print("Unverbunden:", b.GetConnectivity().GetUnconnectedCount(True))
pcbnew.SaveBoard(out, b)
print("gespeichert", out)
print("DRC", pcbnew.WriteDRCReport(b, "drc.rpt", pcbnew.EDA_UNITS_MILLIMETRES, True))
