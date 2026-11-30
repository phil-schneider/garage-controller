"""Baut aus firmware/garage-web.js eine eigenständige Demo-Seite (Beispielwerte, kein Controller nötig).

Aufruf:  python3 firmware/tools/webseite_demo.py firmware/garage-web.js site/webseite/index.html
Wird vom GitHub-Workflow pages.yml genutzt (https://phil-schneider.github.io/garage-controller/webseite/).
"""
import pathlib
import sys

js = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
out = pathlib.Path(sys.argv[2])
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(
    '<!DOCTYPE html><html lang="de"><head><meta charset="UTF-8">'
    "<title>Garage-Controller – Weboberfläche (Demo)</title></head><body>"
    "<esp-app></esp-app><script>window.GARAGE_DEMO=true;</script>"
    '<script type="module">\n' + js.replace("</script", "<\\/script") + "\n</script></body></html>\n",
    encoding="utf-8",
)
print(f"{out} geschrieben ({out.stat().st_size} Bytes)")
