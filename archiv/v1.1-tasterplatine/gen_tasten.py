#!/usr/bin/python3
"""Tasterplatine für den Garage-Controller v1.1:
4 × Cherry-MX (PCB-Mount) + 4 × SK6812MINI-E (Reverse-Mount, Unterseite),
Stecker J1 (JST-XH 7) zum Hauptplatinen-Stecker J15, J2 (JST-XH 4, Pin 3+4 frei) Daten zum Gehäuse-LED-Band.
v1.1.4: PH durch XH ersetzt (eine Steckerfamilie im ganzen Gerät).
Oberseite (F) = Schalterseite = Richtung Front. Alle SMD-Teile auf der Unterseite (B)."""
import pcbnew, sys, json

FP = "/usr/share/kicad/footprints/"
W, H = 62.0, 36.0
CX, CY = W / 2, H / 2
board = pcbnew.BOARD()
board.SetCopperLayerCount(2)
nets = {}
def net(n):
    if n not in nets:
        x = pcbnew.NETINFO_ITEM(board, n); board.Add(x); nets[n] = x
    return nets[n]

PARTS = []
def place(ref, lib, fpname, value, x, y, rot, padnets, lcsc="", note="", bottom=False, fp=None):
    if fp is None:
        fp = pcbnew.FootprintLoad(FP + lib + ".pretty", fpname)
        fp.SetFPID(pcbnew.LIB_ID(lib, fpname))
    fp.SetReference(ref); fp.SetValue(value)
    if fp.GetLayer() == pcbnew.B_Cu and not bottom:
        fp.Reference().SetLayer(pcbnew.B_SilkS); fp.Reference().SetMirrored(True)
        fp.Value().SetLayer(pcbnew.B_Fab); fp.Value().SetVisible(False)
    board.Add(fp)
    fp.SetOrientationDegrees(rot)
    fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    if bottom:
        fp.Flip(fp.GetPosition(), False)
    for pad in fp.Pads():
        n = padnets.get(pad.GetNumber())
        if n:
            pad.SetNet(net(n))
    PARTS.append(dict(ref=ref, value=value, footprint=f"{lib}:{fpname}", lcsc=lcsc, note=note,
                      x=x, y=y, rot=rot, bottom=bottom,
                      smd=bool(fp.GetAttributes() & pcbnew.FP_SMD)))
    return fp

def sk6812mini_e():
    """Reverse-Mount-Footprint (Abmessungen nach Adafruit NeoKey), Lage von oben gesehen, Linse zeigt nach oben:
    Ausschnitt 3,6 × 3,2 mm, Pads 1,2 × 0,9 mm auf der Unterseite.
    Pinlage wie OPSCO-Datenblatt, Draufsicht auf die Linse: VDD oben links, DOUT unten links,
    DIN oben rechts, GND unten rechts. Bis v1.1 (Stand 30.11.2026) war die Pinlage gespiegelt;
    der JLC-Footprint von C5149201 (auf der Unterseite) entspricht jetzt dieser Lage."""
    fp = pcbnew.FOOTPRINT(board)
    fp.SetFPID(pcbnew.LIB_ID("Garage", "SK6812MINI-E_Reverse"))
    fp.SetAttributes(pcbnew.FP_SMD)
    fp.SetLayer(pcbnew.B_Cu)          # direkt als Unterseiten-Bauteil aufgebaut (Koordinaten = Sicht von oben)
    lay = pcbnew.LSET(); lay.AddLayer(pcbnew.B_Cu); lay.AddLayer(pcbnew.B_Mask); lay.AddLayer(pcbnew.B_Paste)
    for num, x, y in (("1", -2.65, -0.75), ("2", -2.65, 0.75), ("3", 2.65, 0.75), ("4", 2.65, -0.75)):
        p = pcbnew.PAD(fp)
        p.SetNumber(num); p.SetShape(pcbnew.PAD_SHAPE_RECT); p.SetAttribute(pcbnew.PAD_ATTRIB_SMD)
        p.SetLayerSet(lay)
        p.SetSize(pcbnew.VECTOR2I(pcbnew.FromMM(1.2), pcbnew.FromMM(0.9)))
        p.SetPos0(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
        p.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
        fp.Add(p)
    # Ausschnitt für den LED-Körper
    for (x1, y1, x2, y2) in ((-1.8, -1.6, 1.8, -1.6), (1.8, -1.6, 1.8, 1.6), (1.8, 1.6, -1.8, 1.6), (-1.8, 1.6, -1.8, -1.6)):
        s = pcbnew.FP_SHAPE(fp); s.SetShape(pcbnew.SHAPE_T_SEGMENT); s.SetLayer(pcbnew.Edge_Cuts)
        s.SetStart0(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
        s.SetEnd0(pcbnew.VECTOR2I(pcbnew.FromMM(x2), pcbnew.FromMM(y2)))
        s.SetWidth(pcbnew.FromMM(0.1)); fp.Add(s)
    # Bestückungsdruck: Pin-1-Markierung (VDD) und Pinnamen
    for txt, x, y in (("VDD", -4.9, -0.75), ("DO", -4.6, 0.75), ("GND", 4.9, 0.75), ("DI", 4.6, -0.75)):
        t = pcbnew.FP_TEXT(fp); t.SetText(txt); t.SetLayer(pcbnew.B_SilkS); t.SetMirrored(True)
        t.SetPos0(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
        t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(0.8), pcbnew.FromMM(0.8)))
        t.SetTextThickness(pcbnew.FromMM(0.12)); fp.Add(t)
    c = pcbnew.FP_SHAPE(fp); c.SetShape(pcbnew.SHAPE_T_CIRCLE); c.SetLayer(pcbnew.B_SilkS)
    c.SetCenter0(pcbnew.VECTOR2I(pcbnew.FromMM(-3.6), pcbnew.FromMM(-1.6)))
    c.SetEnd0(pcbnew.VECTOR2I(pcbnew.FromMM(-3.35), pcbnew.FromMM(-1.6))); c.SetWidth(pcbnew.FromMM(0.15)); fp.Add(c)
    cy = pcbnew.FP_SHAPE(fp); cy.SetShape(pcbnew.SHAPE_T_RECT); cy.SetLayer(pcbnew.B_CrtYd)
    cy.SetStart0(pcbnew.VECTOR2I(pcbnew.FromMM(-3.5), pcbnew.FromMM(-1.9)))
    cy.SetEnd0(pcbnew.VECTOR2I(pcbnew.FromMM(3.5), pcbnew.FromMM(1.9))); cy.SetWidth(pcbnew.FromMM(0.05)); fp.Add(cy)
    return fp

# Schalterpositionen (von vorne gesehen): oben links Tor auf, oben rechts Tor zu,
# unten links Stopp, unten rechts Licht. Abstand wie im Gehäuse (±17 / ±9 mm).
DX, DY = 17.0, 9.0
KEYS = [("Tor auf", -DX, -DY), ("Tor zu", DX, -DY), ("Stopp", -DX, DY), ("Licht", DX, DY)]
LED_DY = 4.7      # LED-Fenster des MX-Schalters liegt 4,7 mm unterhalb der Mitte (gegenüber den Pins)

chain = ["LED_DIN", "D1", "D2", "D3", "LED_DOUT"]
for i, (name, dx, dy) in enumerate(KEYS):
    sx, sy = CX + dx, CY + dy
    # KiCad-MX-Footprint: Ursprung = Pin 1, Schaltermitte bei (-2,54 / +5,08)
    place(f"SW{i+1}", "Button_Switch_Keyboard", "SW_Cherry_MX_1.00u_PCB", f"MX {name}",
          sx + 2.54, sy - 5.08, 0, {"1": f"BTN{i+1}", "2": "GND"}, note="Cherry-MX-kompatibel, PCB-Mount (5 Pins)")
    place(f"LED{i+1}", "Garage", "SK6812MINI-E_Reverse", "SK6812MINI-E", sx, sy + LED_DY, 0,
          {"1": "+5V", "2": chain[i + 1], "3": "GND", "4": chain[i]}, "C5149201",
          note="Reverse-Mount auf der Unterseite, Linse nach vorne", bottom=False, fp=sk6812mini_e())
    PARTS[-1]["bottom"] = True
    place(f"C{i+1}", "Capacitor_SMD", "C_0805_2012Metric", "100nF", sx + (6.5 if dx < 0 else -6.5), sy + LED_DY + 2.6, 0,
          {"1": "+5V", "2": "GND"}, "C49678", bottom=True)

# Stecker (Unterseite): J1 zu J15 der Hauptplatine, J2 Daten zum Gehäuse-LED-Band
import os
J1X, J1Y = float(os.environ.get("J1X", 3.4)), float(os.environ.get("J1Y", 12.0))
J2X, J2Y = float(os.environ.get("J2X", 58.6)), float(os.environ.get("J2Y", 25.5))
place("J1", "Connector_JST", "JST_XH_B7B-XH-A_1x07_P2.50mm_Vertical", "zu J15", J1X, J1Y, 90,
      {"1": "GND", "2": "BTN1", "3": "BTN2", "4": "BTN3", "5": "BTN4", "6": "+5V", "7": "LED_DIN"},
      note="JST-XH 7 stehend, Unterseite. Gleiche Reihenfolge wie J15", bottom=True)
place("J2", "Connector_JST", "JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical", "LED-Band", J2X, J2Y, 270,
      {"1": "LED_DOUT", "2": "GND"}, note="JST-XH 4 stehend, Unterseite: 1 = DATA, 2 = GND zum Band (Strom über J3), 3+4 frei", bottom=True)

# Umriss + Lichtfenster (BH1750) + Montage nur über die Schalter
def edge(x1, y1, x2, y2):
    s = pcbnew.PCB_SHAPE(board); s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
    s.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(x2), pcbnew.FromMM(y2)))
    s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(pcbnew.FromMM(0.1)); board.Add(s)
edge(0, 0, W, 0); edge(W, 0, W, H); edge(W, H, 0, H); edge(0, H, 0, 0)
hole = pcbnew.PCB_SHAPE(board); hole.SetShape(pcbnew.SHAPE_T_CIRCLE); hole.SetLayer(pcbnew.Edge_Cuts)
hole.SetCenter(pcbnew.VECTOR2I(pcbnew.FromMM(CX), pcbnew.FromMM(CY)))
hole.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(CX + 2.5), pcbnew.FromMM(CY))); hole.SetWidth(pcbnew.FromMM(0.1)); board.Add(hole)

def text(s, x, y, size, layer):
    t = pcbnew.PCB_TEXT(board); t.SetText(s); t.SetLayer(layer)
    t.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    t.SetTextSize(pcbnew.VECTOR2I(pcbnew.FromMM(size), pcbnew.FromMM(size)))
    t.SetTextThickness(pcbnew.FromMM(size * 0.15))
    if layer == pcbnew.B_SilkS: t.SetMirrored(True)
    board.Add(t)
text("GARAGE TASTER v1.1", CX, H - 1.6, 1.0, pcbnew.B_SilkS)
text("BH1750", CX, CY + 3.8, 0.8, pcbnew.B_SilkS)

# Sperrflächen für Leiterbahnen/Vias: Rand, LED-Ausschnitte, Lichtloch (der Autorouter kennt innere Ausschnitte nicht)
def keepout(pts):
    ra = pcbnew.ZONE(board); ra.SetIsRuleArea(True)
    ra.SetDoNotAllowTracks(True); ra.SetDoNotAllowVias(True)
    ra.SetDoNotAllowCopperPour(True); ra.SetDoNotAllowPads(False); ra.SetDoNotAllowFootprints(False)
    ls = pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu); ls.AddLayer(pcbnew.B_Cu); ra.SetLayerSet(ls)
    ol = ra.Outline(); ol.NewOutline()
    for x, y in pts: ol.Append(pcbnew.FromMM(x), pcbnew.FromMM(y))
    board.Add(ra)
def box(x1, y1, x2, y2): keepout([(x1, y1), (x2, y1), (x2, y2), (x1, y2)])
E = 0.6
box(0, 0, W, E); box(0, H - E, W, H); box(0, 0, E, H); box(W - E, 0, W, H)
for (_, dx, dy) in KEYS:
    lx, ly = CX + dx, CY + dy + LED_DY
    box(lx - 2.3, ly - 2.1, lx + 2.3, ly + 2.1)
import math
keepout([(CX + 3.1 * math.cos(a * math.pi / 8), CY + 3.1 * math.sin(a * math.pi / 8)) for a in range(16)])

out = sys.argv[1] if len(sys.argv) > 1 else "tasten.kicad_pcb"
pcbnew.SaveBoard(out, board)
json.dump(PARTS, open("parts.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(PARTS), "Teile,", len(nets), "Netze")
