"""Baut aus firmware/garage-controller.yaml eine PC-Version (ESPHome-Plattform „host“).

Tor-, Laser-, Einpark- und Display-Logik bleiben unverändert, nur die Hardware wird ersetzt:
Pins und I2C-Sensoren durch Test-Schalter, das Display durch ein SDL-Fenster.

Aufruf:  python3 pc_firmware.py <Ausgabeordner> [Ordner mit Roboto-Regular.ttf, Roboto-Medium.ttf und Roboto-Bold.ttf]
         (ohne Schriften-Ordner lädt ESPHome sie von Google Fonts)
Danach:  esphome compile <Ausgabeordner>/garage-pc.yaml     (braucht libsdl2-dev)
"""
import pathlib
import sys

import yaml

HIER = pathlib.Path(__file__).resolve().parent


class Tag(str):
    pass


class L(yaml.SafeLoader):
    pass


class D(yaml.SafeDumper):
    def ignore_aliases(self, data):
        return True


for t in ("!lambda", "!secret"):
    L.add_constructor(t, lambda l, n, t=t: type("T", (Tag,), {"tag": t})(n.value))
D.add_multi_representer(Tag, lambda d, v: d.represent_scalar(v.tag, str(v), style="|"))

# Lambdas mit Hardware-Zugriff
ERSATZ = {"id(uart_luna)": "test_uart", "id(uart_luna2)": "test_uart"}


def ersetze(x):
    if isinstance(x, dict):
        return {k: ersetze(v) for k, v in x.items()}
    if isinstance(x, list):
        return [ersetze(v) for v in x]
    if isinstance(x, str):
        neu = str(x)
        for a, b in ERSATZ.items():
            neu = neu.replace(a, b)
        return type(x)(neu) if isinstance(x, Tag) else neu
    return x


def bauen(schriften=None):
    c = yaml.load((HIER.parent / "garage-controller.yaml").read_text(encoding="utf-8"), L)
    for k in ("esp32 psram wifi captive_portal ota web_server debug esp32_ble_tracker bluetooth_proxy "
              "i2c pca9554 spi uart ld2410").split():
        c.pop(k, None)
    c = ersetze(c)
    c["host"] = {}
    c["substitutions"]["name"] = "garage-pc"
    c["esphome"]["includes"] = ["test_uart.h"]
    c["logger"] = {"level": "INFO"}
    c["api"] = {"reboot_timeout": "0s"}
    lam = lambda t: type("T", (Tag,), {"tag": "!lambda"})(t)

    aus = []
    for o in c["output"]:
        art = "binary" if o["platform"] == "gpio" else "float"
        aus.append({"platform": "template", "id": o["id"], "type": art, "write_action": [{"lambda": ""}]})
    aus.append({"platform": "template", "id": "led_dummy", "type": "float", "write_action": [{"lambda": ""}]})
    c["output"] = aus

    for s in c["switch"]:
        if s["platform"] == "gpio":      # Relais: als Schalter sichtbar, damit der Test sie überwachen kann
            s.update(platform="template", optimistic=True, name="HW " + s["id"], internal=False)
            s.pop("pin")
    for n in ("reed_open", "reed_closed", "motor", "radar"):
        c["switch"].append({"platform": "template", "id": "hw_" + n, "name": "HW " + n, "optimistic": True})

    for x in c["select"]:
        if x["id"] == "farbfolge":
            x.pop("on_value")            # greift auf den echten LED-Ausgang zu

    licht = []
    for l in c["light"]:
        if l["platform"] == "monochromatic":
            licht.append(l)
            continue
        if l["id"] == "led_chain":
            continue
        licht.append({"platform": "monochromatic", "id": l["id"], "name": l["name"], "output": "led_dummy",
                      "effects": [{"pulse": {"name": n}} for n in ("Status", "Warnblinken", "Parkposition", "Torfahrt", "Einparken")],
                      **({"on_state": l["on_state"]} if "on_state" in l else {})})
    c["light"] = licht

    sens = []
    for s in c["sensor"]:
        p = s["platform"]
        if p in ("template", "uptime"):
            sens.append(s)
        elif p == "sht4x":
            sens += [{"platform": "template", **s["temperature"], "lambda": lam("return 8.4;")},
                     {"platform": "template", **s["humidity"], "lambda": lam("return 61;")}]
        elif p == "bh1750":
            sens.append({**{k: v for k, v in s.items()}, "platform": "template", "lambda": lam("return 200;")})
        elif p in ("wifi_signal", "internal_temperature"):
            sens.append({"platform": "template", "id": s["id"], "lambda": lam("return %s;" % ("-61" if p == "wifi_signal" else "47"))})
        elif p == "debug":
            sens.append({"platform": "template", "id": s["free"]["id"], "lambda": lam("return 145000;")})
        elif p == "vl53l1x":
            sens.append({"platform": "template", "id": s["id"], "internal": True})
    c["sensor"] = sens

    roh = {"reed_open_raw": "reed_open", "reed_closed_raw": "reed_closed", "motor_raw": "motor", "radar_raw": "radar"}
    bins = []
    for b in c["binary_sensor"]:
        if b["platform"] == "template":
            bins.append(b)
        elif b["platform"] == "ld2410":
            bins.append({"platform": "template", "id": "radar_raw", "lambda": lam("return id(hw_radar).state;")})
        elif b.get("id") in roh:
            bins.append({"platform": "template", "id": b["id"], "lambda": lam(f"return id(hw_{roh[b['id']]}).state;")})
    c["binary_sensor"] = bins

    muster = {"info_ip": "192.168.1.57", "info_ssid": "Muster-WLAN", "info_esphome": "2026.12.2", "info_reset": "Reset due to power-on event"}
    c["text_sensor"] = [t for t in c["text_sensor"] if t["platform"] == "template"] + [
        {"platform": "template", "id": k, "update_interval": "1s", "lambda": lam(f'return std::string("{v}");')} for k, v in muster.items()]
    for t in c["text_sensor"]:
        if t.get("id") == "part_state":
            t["lambda"] = lam('return std::string("Laser vorne=ok;Laser hinten=ok;Bewegungsmelder=ok;Touch=ok;Port-Expander=kein Signal;");')

    if schriften:
        for f in c["font"]:
            f["file"] = str(pathlib.Path(schriften).resolve() / ("Roboto-Bold.ttf" if "@700" in f["file"] else "Roboto-Medium.ttf" if "@500" in f["file"] else "Roboto-Regular.ttf"))
    c["display"] = [{"platform": "sdl", "id": "lcd", "auto_clear_enabled": False, "update_interval": "never",
                     "dimensions": {"width": 320, "height": 480}}]
    c["lvgl"].pop("rotation", None)      # nur für den Einbau im Gehäuse, am PC aufrecht
    c["touchscreen"] = [{"platform": "sdl", "id": "touch", "on_touch": c["touchscreen"][0]["on_touch"]}]
    return c


if __name__ == "__main__":
    ziel = pathlib.Path(sys.argv[1])
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel / "garage-pc.yaml").write_text(
        yaml.dump(bauen(sys.argv[2] if len(sys.argv) > 2 else None), Dumper=D, allow_unicode=True, sort_keys=False), encoding="utf-8")
    (ziel / "test_uart.h").write_text(
        "#pragma once\n#include <cstdint>\n"
        "struct TestUart { int available() { return 0; } bool read_byte(uint8_t *) { return false; } };\n"
        "static TestUart test_uart;\n", encoding="utf-8")
    print(ziel / "garage-pc.yaml")
