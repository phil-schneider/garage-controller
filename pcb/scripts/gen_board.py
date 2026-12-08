#!/usr/bin/python3
"""Generiert die Garage-Controller-Platine (KiCad 7) inkl. Netzliste und Platzierung."""
import pcbnew, sys, json

FP = "/usr/share/kicad/footprints/"
W, H = 110.0, 80.0
# v1.1 Platzierung neuer Teile
J19X, J19Y, J19R = 43.0, 36.2, 90      # Display-Wannenstecker (Pin 1)
J16X, J16Y = 38.0, 45.0                # Erweiterung 2x8 (Pin 1)
BLX, BLY = 71.0, 42.5                  # Backlight-Schalter
EXX, EXY, EXR = 88.0, 13.0, 0          # PCA9555
J11Y, J12Y = 17.4, 31.0                # rechte Steckerreihe (v1.1.4: J13 jetzt 4-polig)
J13Y, J14Y, J15Y = 44.6, 53.2, 76.4
# v1.2: Taster-LEDs direkt auf der Hauptplatine (Tasterplatine entfällt).
# Je Taster eine WS2812B-2020 unter dem äusseren Flügel der Kappe; ein gedruckter Lichtschacht
# an der Schalterplatte führt das Licht 18 mm nach vorne in die Kammer unter der Kappe.
# Gehäuse: u = y - 38, v = x + 4 (garage-gehaeuse.scad: PCB_U0, PCB_V0).
# Tasten-Mitten (Gehäuse): u = ±17, v = 40,6 (oben) / 22,6 (unten) -> Platine x 36,6 / 18,6.
# Schacht-Mitte: u = ±27,6 (LED_U), v = Tastenmitte + LED_DV  -> muss zu LED_U/LED_DV in der .scad passen.
KEY_X   = (36.6, 18.6)                 # obere / untere Tastenreihe (Platinen-x)
LED_DV  = (-1.5, 3.0)                  # Schacht-Versatz in v je Reihe: oben 1,5 mm nach unten (Abstand ESP32-Modul),
                                       # unten 3 mm nach oben (frei von F2/L1)
LED_Y   = (38.0 - 27.6, 38.0 + 27.6)   # links / rechts (von vorne gesehen)
SHAFT_IN = (7.0, 4.0)                  # Innenmass Schacht (x, y) – Wand 1,0 mm

board = pcbnew.BOARD()
board.SetCopperLayerCount(2)
nets = {}
def net(name):
    if name is None:
        return None
    if name not in nets:
        n = pcbnew.NETINFO_ITEM(board, name)
        board.Add(n)
        nets[name] = n
    return nets[name]

PARTS = []   # für BOM/CPL
def place(ref, lib, fpname, value, x, y, rot, padnets, lcsc="", note=""):
    fp = pcbnew.FootprintLoad(FP + lib + ".pretty", fpname)
    if fp is None:
        sys.exit(f"Footprint fehlt: {lib}:{fpname}")
    fp.SetReference(ref)
    fp.SetValue(value)
    fp.SetFPID(pcbnew.LIB_ID(lib, fpname))
    board.Add(fp)
    fp.SetOrientationDegrees(rot)
    fp.SetPosition(pcbnew.VECTOR2I(pcbnew.FromMM(x), pcbnew.FromMM(y)))
    for pad in fp.Pads():
        n = padnets.get(pad.GetNumber())
        if n:
            pad.SetNet(net(n))
    PARTS.append(dict(ref=ref, value=value, footprint=f"{lib}:{fpname}", lcsc=lcsc,
                      note=note, x=x, y=y, rot=rot,
                      smd=bool(fp.GetAttributes() & pcbnew.FP_SMD)))
    return fp

def R(ref, val, x, y, a, b, rot=0, size="0805", lcsc=""):
    place(ref, "Resistor_SMD", f"R_{size}_{'2012' if size=='0805' else '3216'}Metric",
          val, x, y, rot, {"1": a, "2": b}, lcsc)
def C(ref, val, x, y, a, b, rot=0, size="0805", lcsc=""):
    place(ref, "Capacitor_SMD", f"C_{size}_{'2012' if size=='0805' else '3216'}Metric",
          val, x, y, rot, {"1": a, "2": b}, lcsc)
def Dsod(ref, x, y, k, a, rot=0):
    place(ref, "Diode_SMD", "D_SOD-123", "1N4148W", x, y, rot, {"1": k, "2": a}, "C81598")
def NMOS(ref, x, y, g, d, rot=0):
    place(ref, "Package_TO_SOT_SMD", "SOT-23", "AO3400A", x, y, rot,
          {"1": g, "2": "GND", "3": d}, "C20917")

LC = dict(R10k="C17414", R1k="C17513", R4k7="C17673", R5k1="C27834", R330="C17630",
          R100k="C149504", C100n="C49678", C1u="C28323", C10u="C15850", C22u="C45783")

# ------------------------------------------------------------------ Strom
place("J1", "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_PT-1,5-3-3.5-H_1x03_P3.50mm_Horizontal",
      "12V IN", 5, 73, 0, {"1": "VIN_RAW", "2": "GND"}, note="+12V (Pin1) / GND (Pin2), Pin 3 frei")
place("F1", "Fuse", "Fuse_2920_7451Metric", "PTC 3A hold", 7, 63, 90,
      {"1": "VIN_RAW", "2": "VIN_F"}, "C2943634", note="rückstellende Sicherung 2920, 3 A / 16 V+")
place("D1", "Diode_SMD", "D_SMA", "SS54", 7, 54, 90,
      {"1": "+12V", "2": "VIN_F"}, "C22452", note="Verpolschutz Schottky 5A")
C("C1", "10uF/25V", 12, 44, "+12V", "GND", 90, "1206", lcsc="C13585")
C("C2", "10uF/25V", 15, 44, "+12V", "GND", 90, "1206", lcsc="C13585")
C("C3", "100nF", 18, 44, "+12V", "GND", 90, lcsc=LC["C100n"])
place("U2", "Package_TO_SOT_SMD", "SOT-23-6", "TPS54202DDCR", 15, 50, 0,
      {"1": "GND", "2": "SW", "3": "+12V", "4": "FB", "6": "BST"}, "C191884", note="Buck 12V->5V 2A")
C("C4", "100nF", 15, 54.5, "BST", "SW", 0, lcsc=LC["C100n"])
place("L1", "Inductor_SMD", "L_Sunlord_SWPA6045S", "10uH 3A", 22.5, 57, 0,
      {"1": "SW", "2": "+5V"}, "C79272", note="geschirmt, Isat >= 2.5A")
R("R1", "100k 1%", 21, 49.5, "+5V", "FB", 90, lcsc=LC["R100k"])
R("R2", "13k 1%", 18.5, 49.5, "FB", "GND", 90, lcsc="C17455")
C("C5", "22uF/10V", 28, 49, "+5V", "GND", 90, lcsc=LC["C22u"])
C("C6", "22uF/10V", 31, 49, "+5V", "GND", 90, lcsc=LC["C22u"])

# USB-C (nur Flashen/Debug) + Diode in 5V-Schiene
place("J2", "Connector_USB", "USB_C_Receptacle_HRO_TYPE-C-31-M-12", "USB-C", 4.3, 16, 270,
      {"A4": "VBUS", "B4": "VBUS", "A9": "VBUS", "B9": "VBUS",
       "A1": "GND", "B1": "GND", "A12": "GND", "B12": "GND", "S1": "GND",
       "A5": "CC1", "B5": "CC2", "A6": "USB_DP", "B6": "USB_DP",
       "A7": "USB_DN", "B7": "USB_DN"}, "C165948")
R("R3", "5.1k", 12, 9, "CC1", "GND", 0, lcsc=LC["R5k1"])
R("R4", "5.1k", 12, 23, "CC2", "GND", 0, lcsc=LC["R5k1"])
place("D2", "Diode_SMD", "D_SMA", "SS34", 14, 28, 0, {"1": "+5V", "2": "VBUS"}, "C8678")

# 3,3 V
place("U3", "Package_TO_SOT_SMD", "SOT-223-3_TabPin2", "AMS1117-3.3", 22, 36, 0,
      {"1": "GND", "2": "+3V3", "3": "+5V"}, "C6186")
C("C7", "10uF", 15, 36, "+5V", "GND", 90, lcsc=LC["C10u"])
C("C8", "22uF", 29, 33, "+3V3", "GND", 90, lcsc=LC["C22u"])
C("C9", "100nF", 32, 33, "+3V3", "GND", 90, lcsc=LC["C100n"])

# ------------------------------------------------------------------ ESP32-S3
# v1.1: Taster/Reed/Wasser/Radar-OUT/Status-LED über PCA9555 (U8), dafür SPI-Display.
# Modul-Pin -> GPIO: 4..7=IO4..7, 8/9=IO15/16, 10/11=IO17/18, 12=IO8, 15=IO3, 17=IO9,
# 18..21=IO10..13, 22=IO14, 23=IO21, 24=IO47, 25=IO48, 31..35=IO38..42, 36=IO44, 37=IO43, 38=IO2, 39=IO1
esp = {"1": "GND", "40": "GND", "41": "GND", "2": "+3V3", "3": "EN", "27": "IO0",
       "13": "USB_DN", "14": "USB_DP",
       "4": "REL1_DRV", "5": "REL2_DRV", "6": "REL3_DRV", "7": "LCD_RST",
       "37": "LD_TXD", "36": "LD_RXD", "38": "LUNA_TXD", "39": "LUNA_RXD",
       "12": "SDA", "17": "SCL",
       "18": "LCD_CS", "19": "LCD_MOSI", "20": "LCD_SCK", "21": "EXP_INT",
       "32": "BLINK", "33": "LCD_DC", "34": "BL_PWM", "35": "TP_INT",
       "23": "BUZ", "25": "EXP_IO48", "31": "LED_DATA3V", "15": "EXP_IO3",
       "8": "EXP_IO15", "9": "EXP_IO16", "10": "LUNA2_TXD", "11": "LUNA2_RXD",
       "22": "EXP_IO14", "24": "LED2_DATA3V"}
# v1.1.1: WROOM-1U mit U.FL-Buchse für externe WLAN-Antenne (Pigtail -> RP-SMA am Gehäuse).
# Gleiche Pads wie WROOM-1; der 1U-Footprint hat den Ursprung in der Modulmitte (19,2 mm lang),
# deshalb 3,15 mm tiefer gesetzt -> alle Pads liegen exakt wie beim WROOM-1 (y 7,5).
# Das Modul ragt nicht mehr über den Rand (Oberkante y = 1,05), keine Antennen-Sperrfläche mehr.
u1 = place("U1", "RF_Module", "ESP32-S3-WROOM-1U", "ESP32-S3-WROOM-1U-N16R8", 50, 7.5 + 3.15, 0, esp, "C3013946",
           note="U.FL (IPEX MHF I) für externe 2,4-GHz-Antenne")
for p in u1.Pads():   # Thermal-Vias auf JLC-Standardbohrung 0,3 mm
    if p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH and pcbnew.ToMM(p.GetDrillSize().x) < 0.3:
        p.SetDrillSize(pcbnew.VECTOR2I(pcbnew.FromMM(0.3), pcbnew.FromMM(0.3)))
for p in u1.Pads():
    if p.GetNumber() == "41":
        p.SetZoneConnection(pcbnew.ZONE_CONNECTION_FULL)
C("C10", "10uF", 37, 4, "+3V3", "GND", 90, lcsc=LC["C10u"])
C("C11", "100nF", 38.6, 8, "+3V3", "GND", 90, lcsc=LC["C100n"])
R("R5", "10k", 34.5, 15.3, "+3V3", "EN", 90, lcsc=LC["R10k"])
C("C12", "1uF", 37.5, 15.3, "EN", "GND", 90, lcsc=LC["C1u"])
R("R6", "10k", 35, 19, "+3V3", "IO0", 90, lcsc=LC["R10k"])
place("SW1", "Button_Switch_SMD", "SW_Push_1P1T_XKB_TS-1187A", "RESET", 41, 27, 0,
      {"1": "EN", "2": "GND"}, "C318884")
place("SW2", "Button_Switch_SMD", "SW_Push_1P1T_XKB_TS-1187A", "BOOT", 50, 27, 0,
      {"1": "IO0", "2": "GND"}, "C318884")
# Status-LED jetzt am Expander (P1.0, aktiv low): 3V3 -> R9 -> LED -> LED_STAT
place("D5", "LED_SMD", "LED_0805_2012Metric", "LED grün", 56, 26, 0, {"1": "LED_STAT", "2": "LED_A"}, "C2297")
R("R9", "1k", 60, 26, "+3V3", "LED_A", 0, lcsc=LC["R1k"])
# Erweiterung 2x8: ungerade Reihe = schnelle ESP-GPIOs, gerade Reihe = Expander P1.2..P1.7
place("J16", "Connector_PinHeader_2.54mm", "PinHeader_2x08_P2.54mm_Vertical", "EXP 2x8", J16X, J16Y, 90,
      {"1": "+3V3", "3": "EXP_IO3", "5": "EXP_IO14", "7": "EXP_IO15", "9": "EXP_IO16",
       "11": "EXP_IO48", "13": "+5V", "15": "GND",
       "2": "GND", "4": "XP12", "6": "XP13", "8": "XP14", "10": "XP15", "12": "XP16",
       "14": "XP17", "16": "+3V3"}, note="Erweiterung, Stiftleiste 2x8 oder unbestückt")

# ------------------------------------------------------------------ Display (v1.1)
# J19: Wannenstecker 2x7 für Flachbandkabel zum 3,5"/4"-Display (ST7796S + FT6336U)
place("J19", "Connector_IDC", "IDC-Header_2x07_P2.54mm_Vertical", "DISPLAY 2x7", J19X, J19Y, J19R,
      {"1": "+5V", "2": "+3V3", "3": "GND", "4": "GND", "5": "LCD_CS", "6": "LCD_DC",
       "7": "LCD_MOSI", "8": "LCD_SCK", "9": "LCD_RST", "10": "BL_OUT", "11": "SDA",
       "12": "SCL", "13": "TP_INT", "14": "TP_RST"}, note="Wannenstecker 2x7, 2,54 mm")
# Backlight: GPIO41 -> Q5 (N-FET) zieht Gate von Q6 (P-FET) -> BL_OUT aus 3,3 V. High = an.
NMOS("Q5", BLX, BLY, "BL_G", "BL_PG", 0)
R("R60", "1k", BLX - 3.6, BLY - 1.2, "BL_PWM", "BL_G", 90, lcsc=LC["R1k"])
R("R61", "100k", BLX - 5.6, BLY - 1.2, "BL_G", "GND", 90, lcsc=LC["R100k"])
place("Q6", "Package_TO_SOT_SMD", "SOT-23", "AO3401A", BLX + 4.2, BLY, 0,
      {"1": "BL_PG", "2": "+3V3", "3": "BL_OUT"}, "C15127", note="P-FET Backlight-Schalter")
R("R62", "10k", BLX + 1.8, BLY + 2.8, "+3V3", "BL_PG", 0, lcsc=LC["R10k"])

# ------------------------------------------------------------------ I/O-Expander (v1.1)
# PCA9555PW (TSSOP-24), Adresse 0x20 (A0..A2 = GND)
exp = {"1": "EXP_INT", "2": "GND", "3": "GND", "21": "GND", "12": "GND", "24": "+3V3",
       "22": "SCL", "23": "SDA",
       "4": "BTN1", "5": "BTN2", "6": "BTN3", "7": "BTN4",
       "8": "REED_OPEN", "9": "REED_CLOSED", "10": "WATER", "11": "LD_OUT",
       "13": "LED_STAT", "14": "TP_RST",
       "15": "XP12", "16": "XP13", "17": "XP14", "18": "XP15", "19": "XP16", "20": "XP17"}
place("U8", "Package_SO", "TSSOP-24_4.4x7.8mm_P0.65mm", "PCA9555PW", EXX, EXY, EXR, exp, "C128392",
      note="16-Bit-I2C-Expander, Adr. 0x20")
C("C16", "100nF", EXX + 5.5, EXY - 3, "+3V3", "GND", 90, lcsc=LC["C100n"])
R("R63", "10k", EXX + 5.5, EXY + 1.5, "+3V3", "EXP_INT", 90, lcsc=LC["R10k"])

# ------------------------------------------------------------------ Relais
def relay(i, kx, drv, contacts, qx, qy):
    coil = f"REL{i}_COIL"
    gate = f"REL{i}_G"
    place(f"K{i}", "Relay_THT", "Relay_SPDT_Omron_G5V-1", "G5V-1-DC5", kx, 60, 90,
          dict({"2": "+5V", "9": coil}, **contacts), note="Kontakte max. 30 V DC / 1 A")
    NMOS(f"Q{i}", qx, qy, gate, coil)
    R(f"R{10+i*2}", "1k", qx - 4, qy - 2, drv, gate, 0, lcsc=LC["R1k"])
    R(f"R{11+i*2}", "100k", qx - 4, qy + 1.5, gate, "GND", 0, lcsc=LC["R100k"])
    Dsod(f"D{5+i}", qx + 5, qy, "+5V", coil, 90)

relay(1, 47, "REL1_DRV", {"5": "IMP_COM", "6": "IMP_COM", "10": "IMP_NO"}, 49, 50)
relay(2, 61, "REL2_DRV", {"5": "STOP_COM", "6": "STOP_COM", "1": "STOP_NC"}, 63, 50)
relay(3, 86, "REL3_DRV", {"5": "AUX_COM", "6": "AUX_COM", "1": "AUX_NC", "10": "AUX_NO"}, 90, 50)

place("J4", "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_PT-1,5-3-3.5-H_1x03_P3.50mm_Horizontal",
      "TOR IMPULS", 45, 73, 0, {"1": "IMP_NO", "2": "IMP_COM"}, note="an Chamberlain Klemme 1+2, Pin 3 frei")
place("J5", "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_PT-1,5-3-3.5-H_1x03_P3.50mm_Horizontal",
      "TOR STOPP", 58, 73, 0, {"1": "STOP_NC", "2": "STOP_COM"}, note="an Chamberlain Klemme 4+5 (Öffner), Pin 3 frei")
place("J6", "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_PT-1,5-3-3.5-H_1x03_P3.50mm_Horizontal",
      "BLINK IN", 71, 73, 0, {"1": "BLK_P", "2": "BLK_N"}, note="an Chamberlain Klemme 6+7, 10-30 V, Pin 3 frei")
place("J7", "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_PT-1,5-3-3.5-H_1x03_P3.50mm_Horizontal",
      "AUX NO/COM/NC", 85, 73, 0, {"1": "AUX_NO", "2": "AUX_COM", "3": "AUX_NC"})

# Blinklicht-Eingang (Optokoppler)
R("R7", "4.7k 1206", 76, 55, "BLK_P", "OPTO_A", 90, "1206", lcsc="C17936")
Dsod("D3", 79.5, 55, "OPTO_A", "BLK_N", 90)
place("U5", "Package_DIP", "SMDIP-4_W7.62mm", "PC817 (SMD)", 78, 64.5, 0,
      {"1": "OPTO_A", "2": "BLK_N", "3": "GND", "4": "BLINK"}, "C3025163")
R("R8", "10k", 82, 59, "+3V3", "BLINK", 0, lcsc=LC["R10k"])
C("C13", "100nF", 84.2, 66, "BLINK", "GND", 90, lcsc=LC["C100n"])

# ------------------------------------------------------------------ LED-Streifen
place("F2", "Fuse", "Fuse_2920_7451Metric", "PTC 2A hold", 14.3, 62, 90,
      {"1": "+12V", "2": "+12V_LED"}, "C139284", note="LED-Streifen max. 2 A über Platine")
place("U6", "Package_TO_SOT_SMD", "SOT-23-5", "74AHCT1G125", 26, 64, 0,
      {"1": "GND", "2": "LED_DATA3V", "3": "GND", "4": "LED_DATA5", "5": "+5V"}, "C7484",
      note="Pegelwandler 3,3V->5V")
C("C14", "100nF", 22.0, 61.3, "+5V", "GND", 0, lcsc=LC["C100n"])
R("R20", "330", 30, 64, "LED_DATA5", "LED_DOUT", 90, lcsc=LC["R330"])
place("J3", "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_PT-1,5-3-3.5-H_1x03_P3.50mm_Horizontal",
      "LED1 GEHÄUSE 12V/DATA/GND", 20, 73, 0, {"1": "+12V_LED", "2": "KEY_DOUT", "3": "GND"},
      note="Daten kommen aus der 4. Taster-LED (D13)")

# Taster-LEDs (v1.2): Kette U6 -> R20 -> D10 Tor auf -> D11 Tor zu -> D12 Stopp -> D13 Licht -> J3 DATA
# WS2812B-2020: 1 = DOUT, 2 = GND, 3 = DIN, 4 = VDD
KEY_LEDS = [("D10", KEY_X[0], LED_Y[0]), ("D11", KEY_X[0], LED_Y[1]),
            ("D12", KEY_X[1], LED_Y[0]), ("D13", KEY_X[1], LED_Y[1])]
chain = ["LED_DOUT", "KEY_D1", "KEY_D2", "KEY_D3", "KEY_DOUT"]
CAP_OFS = [(-2.6, 0, 90), (2.6, 0, 90), (2.6, 0, 90), (0, 2.4, 0)]   # Abblock-C neben der LED, im Schacht
for i, (ref, kx, ky) in enumerate(KEY_LEDS):
    lx = kx + LED_DV[0 if kx == KEY_X[0] else 1]
    place(ref, "LED_SMD", "LED_WS2812B-2020_PLCC4_2.0x2.0mm", "WS2812B-2020", lx, ky, 0,
          {"1": chain[i + 1], "2": "GND", "3": chain[i], "4": "+5V"}, "C52917434",
          note="Taster-LED, im Lichtschacht")
    dx, dy, cr = CAP_OFS[i]
    C(f"C{30+i}", "100nF", lx + dx, ky + dy, "+5V", "GND", cr, lcsc=LC["C100n"])
place("F3", "Fuse", "Fuse_2920_7451Metric", "PTC 2A hold", 36, 58, 0,
      {"1": "+12V", "2": "+12V_LED2"}, "C139284", note="LED-Streifen 2 max. 2 A über Platine")
place("U7", "Package_TO_SOT_SMD", "SOT-23-5", "74AHCT1G125", 42.5, 65.5, 0,
      {"1": "GND", "2": "LED2_DATA3V", "3": "GND", "4": "LED2_DATA5", "5": "+5V"}, "C7484",
      note="Pegelwandler 3,3V->5V")
C("C15", "100nF", 42.5, 62.6, "+5V", "GND", 0, lcsc=LC["C100n"])
R("R23", "330", 42.5, 68.4, "LED2_DATA5", "LED2_DOUT", 0, lcsc=LC["R330"])
place("J18", "TerminalBlock_Phoenix", "TerminalBlock_Phoenix_PT-1,5-3-3.5-H_1x03_P3.50mm_Horizontal",
      "LED2 TOR 12V/DATA/GND", 31.5, 73, 0, {"1": "+12V_LED2", "2": "LED2_DOUT", "3": "GND"})

# ------------------------------------------------------------------ Summer
place("BZ1", "Buzzer_Beeper", "Buzzer_12x9.5RM7.6", "Summer passiv 5V", 92, 28, 0,
      {"1": "+5V", "2": "BUZ_N"}, note="passiver (magnetischer) Summer, 12 mm")
NMOS("Q4", 84, 40, "BUZ_G", "BUZ_N")
R("R21", "1k", 80, 38, "BUZ", "BUZ_G", 0, lcsc=LC["R1k"])
R("R22", "100k", 80, 41.5, "BUZ_G", "GND", 0, lcsc=LC["R100k"])
Dsod("D9", 88, 40, "+5V", "BUZ_N", 90)

# ------------------------------------------------------------------ Eingänge (RC + Pull-up)
inputs = ["REED_OPEN", "REED_CLOSED", "WATER", "BTN1", "BTN2", "BTN3", "BTN4"]
for i, n in enumerate(inputs):
    y = 9 + i * 3.6
    R(f"R{30+i}", "330", 66, y, f"{n}_EXT", n, 0, lcsc=LC["R330"])
    R(f"R{40+i}", "10k", 71.5, y, "+3V3", n, 0, lcsc=LC["R10k"])
    C(f"C{20+i}", "100nF", 77, y, n, "GND", 0, lcsc=LC["C100n"])
R("R50", "4.7k", 66, 36, "+3V3", "SDA", 0, lcsc=LC["R4k7"])
R("R51", "4.7k", 71.5, 36, "+3V3", "SCL", 0, lcsc=LC["R4k7"])

# ------------------------------------------------------------------ Stecker JST-XH
XH = "Connector_JST"
def xh(ref, n, val, x, y, rot, pins):
    place(ref, XH, f"JST_XH_B{n}B-XH-A_1x0{n}_P2.50mm_Vertical", val, x, y, rot,
          {str(i + 1): p for i, p in enumerate(pins)})
xh("J8", 4, "TF-LUNA", 79, 2.8, 0, ["+5V", "GND", "LUNA_TXD", "LUNA_RXD"])
xh("J9", 5, "LD2410C", 93, 2.8, 0, ["+5V", "GND", "LD_TXD", "LD_RXD", "LD_OUT"])
xh("J15", 5, "TASTER", 106.0, J15Y, 90, ["GND", "BTN1_EXT", "BTN2_EXT", "BTN3_EXT", "BTN4_EXT"])
# v1.2: nur noch die 4 Schalter (Drähte direkt an die MX-Pins), LEDs sitzen auf der Platine
xh("J10", 4, "I2C BH1750", 13, 2.8, 0, ["+3V3", "GND", "SDA", "SCL"])
xh("J17", 4, "TF-LUNA 2", 4, 34, 90, ["+5V", "GND", "LUNA2_TXD", "LUNA2_RXD"])
xh("J11", 4, "I2C VL53L1X", 106.0, J11Y, 90, ["+3V3", "GND", "SDA", "SCL"])
xh("J12", 4, "I2C SHT40", 106.0, J12Y, 90, ["+3V3", "GND", "SDA", "SCL"])
xh("J13", 4, "REED", 106.0, J13Y, 90, ["GND", "REED_OPEN_EXT", "REED_CLOSED_EXT", None])   # Pin 4 frei (einheitlich XH 4)
xh("J14", 2, "RESERVE", 106.0, J14Y, 90, ["GND", "WATER_EXT"])   # bleibt XH 2 (unbestückt), für XH 4 fehlt der Platz

# Befestigungslöcher
for i, (x, y) in enumerate([(3.5, 3.5), (99.5, 76.5), (3.5, 41), (99.5, 65.5)]):
    place(f"H{i+1}", "MountingHole", "MountingHole_3.2mm_M3", "M3", x, y, 0, {})
PARTS[:] = [p for p in PARTS if not p["ref"].startswith("H")]

# ------------------------------------------------------------------ Umriss
def edge(x1, y1, x2, y2):
    s = pcbnew.PCB_SHAPE(board)
    s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
    s.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(x2), pcbnew.FromMM(y2)))
    s.SetLayer(pcbnew.Edge_Cuts)
    s.SetWidth(pcbnew.FromMM(0.1))
    board.Add(s)
edge(0, 0, W, 0); edge(W, 0, W, H); edge(W, H, 0, H); edge(0, H, 0, 0)

# USB-Datenpaare vorverlegen (gesperrt): D- links unter dem Steckergehäuse, D+ rechts
def trk(x1, y1, x2, y2, n, w=0.2, layer=pcbnew.F_Cu):
    t = pcbnew.PCB_TRACK(board)
    t.SetStart(pcbnew.VECTOR2I(pcbnew.FromMM(x1), pcbnew.FromMM(y1)))
    t.SetEnd(pcbnew.VECTOR2I(pcbnew.FromMM(x2), pcbnew.FromMM(y2)))
    t.SetWidth(pcbnew.FromMM(w)); t.SetLayer(layer); t.SetNet(net(n)); t.SetLocked(True)
    board.Add(t)
trk(8.345, 15.25, 6.8, 15.25, "USB_DN"); trk(8.345, 16.25, 6.8, 16.25, "USB_DN")
trk(6.8, 15.25, 6.8, 16.25, "USB_DN")


# Randabstand: Sperrfläche 0,6 mm für Leiterbahnen/Vias
def keepout(x1, y1, x2, y2):
    ra = pcbnew.ZONE(board)
    ra.SetIsRuleArea(True)
    ra.SetDoNotAllowTracks(True); ra.SetDoNotAllowVias(True)
    ra.SetDoNotAllowCopperPour(False); ra.SetDoNotAllowPads(False); ra.SetDoNotAllowFootprints(False)
    ls = pcbnew.LSET(); ls.AddLayer(pcbnew.F_Cu); ls.AddLayer(pcbnew.B_Cu)
    ra.SetLayerSet(ls)
    ol = ra.Outline(); ol.NewOutline()
    for x, y in [(x1, y1), (x2, y1), (x2, y2), (x1, y2)]:
        ol.Append(pcbnew.FromMM(x), pcbnew.FromMM(y))
    board.Add(ra)
E = 0.6
keepout(0, 0, W, E); keepout(0, H - E, W, H); keepout(0, 0, E, H); keepout(W - E, 0, W, H)

# GND-Pins der JST-Stecker voll an die Fläche (sonst nur 1 Thermal-Steg)
for fp in board.GetFootprints():
    if fp.GetReference().startswith("J"):
        for p in fp.Pads():
            if p.GetNetname() == "GND" and p.GetAttribute() == pcbnew.PAD_ATTRIB_PTH:
                p.SetZoneConnection(pcbnew.ZONE_CONNECTION_FULL)

out = sys.argv[1] if len(sys.argv) > 1 else "garage.kicad_pcb"
pcbnew.SaveBoard(out, board)
json.dump(PARTS, open("parts.json", "w"), indent=1, ensure_ascii=False)
print("ok", len(PARTS), "Teile,", len(nets), "Netze")
