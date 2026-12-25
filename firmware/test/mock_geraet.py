"""Simuliertes Gerät für die Weboberfläche: gleiche Adressen wie der ESPHome web_server.

Aufruf:  python3 mock_geraet.py [Port]      dann http://localhost:8080 öffnen
Zum Prüfen: GET /_log = empfangene Befehle, POST /update nimmt eine Datei an und tut nichts damit.
"""
import json
import pathlib
import queue
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

UI = pathlib.Path(__file__).resolve().parent.parent / "garage-web.js"
E, LOG, CLIENTS = {}, [], []


def ent(domain, name, geraet=None, **x):
    i = "/".join([domain] + ([geraet] if geraet else []) + [name])
    E[i] = {"id": i, "domain": domain, "name": name, "entity_category": 0, **({"device": geraet} if geraet else {}), **x}


def sw(n, v, g=None, cat=1): ent("switch", n, g, value=v, state="ON" if v else "OFF", entity_category=cat)
def nb(n, v, lo, hi, st, g=None): ent("number", n, g, value=str(v), state=f"{v} cm", min_value=str(lo), max_value=str(hi), step=str(st), uom="cm", entity_category=1)


ent("cover", "Garagentor", value=0, state="CLOSED", current_operation="IDLE")
ent("text_sensor", "Torstatus", value="geschlossen", state="geschlossen")
ent("text_sensor", "Firmware Version", value="1.1.0", state="1.1.0", entity_category=2)
ent("text_sensor", "Bauteile", value="Laser vorne=ok;Laser hinten=kein Signal;Autosensor=kein Wert (optional);", state="", entity_category=2)
ent("button", "Tor Taste")
ent("sensor", "Temperatur", "Garage Umgebung", value=8.4, state="8.4 °C", uom="°C")
ent("binary_sensor", "Lichtschranke unterbrochen", "Garage Laser vorne", value=False, state="OFF")
ent("binary_sensor", "Laser Fehler", "Garage Laser vorne", value=False, state="OFF", entity_category=2)
ent("binary_sensor", "Präsenz", "Garage Bewegungsmelder", value=True, state="ON")
sw("Simulation", False, "Garage Simulation", 0)
sw("AUX Relais", False, cat=0)
sw("Warnton vor Schliessen", True)
sw("Bei Laser-Ausfall wieder öffnen", True)
nb("Lichtschranke Schwelle", 280, 50, 800, 5)
nb("Parkanzeige Stopp", 60, 10, 300, 5)


class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def senden(self, typ, text):
        d = text.encode()
        self.send_response(200)
        self.send_header("Content-Type", typ + "; charset=utf-8")
        self.send_header("Content-Length", str(len(d)))
        self.end_headers()
        self.wfile.write(d)

    def do_GET(self):
        if self.path == "/0.js": return self.senden("text/javascript", UI.read_text(encoding="utf-8"))
        if self.path == "/_log": return self.senden("application/json", json.dumps(LOG, ensure_ascii=False))
        if self.path != "/events": return self.senden("text/html", "<!DOCTYPE html><html><head><meta charset=UTF-8></head><body><esp-app></esp-app><script src=/0.js></script></body></html>")
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        q = queue.Queue()
        CLIENTS.append(q)
        try:
            self.wfile.write(b'event: ping\ndata: {"title":"Garage","comment":"Simuliert","uptime":5}\n\n')
            for e in E.values(): self.wfile.write(f"event: state\ndata: {json.dumps(e)}\n\n".encode())
            while True:
                try: e = q.get(timeout=5); self.wfile.write(f"event: state\ndata: {json.dumps(e)}\n\n".encode())
                except queue.Empty: self.wfile.write(b"event: ping\ndata: \n\n")
        except OSError:
            CLIENTS.remove(q)

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        daten = self.rfile.read(n)
        u = urllib.parse.urlparse(self.path)
        if u.path == "/update":
            LOG.append(f"update {len(daten)} Bytes")
            return self.senden("text/plain", "Update Successful!")
        i, akt = urllib.parse.unquote(u.path)[1:].rsplit("/", 1)
        p = dict(urllib.parse.parse_qsl(u.query))
        LOG.append(f"{i} {akt} {p}")
        if i not in E: return self.send_error(404)
        e = E[i]
        if e["domain"] == "switch": e["value"] = not e["value"] if akt == "toggle" else akt == "turn_on"; e["state"] = "ON" if e["value"] else "OFF"
        if e["domain"] == "number": e["value"] = p["value"]; e["state"] = p["value"] + " cm"
        for q in CLIENTS: q.put({k: e.get(k) for k in ("id", "value", "state")})
        self.senden("text/plain", "")


if __name__ == "__main__":
    ThreadingHTTPServer(("", int(sys.argv[1]) if len(sys.argv) > 1 else 8080), H).serve_forever()
