#!/usr/bin/env python3
"""Baut aus den STL-Dateien ein Bambu-Studio-Projekt (.3mf) für den Bambu Lab P2S.

  - 5 Druckplatten in sinnvoller Reihenfolge (Testteil zuerst)
  - Filament 1: Bambu PETG HF (Gehäusefarbe), Filament 2: Bambu PETG Translucent
  - Tastenkappen zweifarbig: Kappe transluzent, Symbol als eingelegtes Teil in Filament 1
  - Prozess "0.20mm Standard @BBL P2S" mit 3 Wänden und 20 % Füllung,
    Diffusor und Kappen 100 % Füllung (gleichmässiges Licht)

Der Aufbau folgt dem Projektformat von Bambu Studio (3D/3dmodel.model mit
Komponenten, 3D/Objects/*.model, Metadata/model_settings.config,
Metadata/project_settings.config). In project_settings.config stehen nur die
Systemprofile und die geänderten Werte – Bambu Studio ergänzt den Rest aus
seinen eigenen Profilen.

Aufruf: python3 make_3mf.py <stl-ordner> <ausgabe.3mf> [<vorschau-ordner>]
"""
import datetime
import json
import os
import sys
import zipfile

import numpy as np
import trimesh

BED = 256.0
GAP = 1.0 / 5.0                         # Abstand der Platten in Bambu Studio (LOGICAL_PART_PLATE_GAP)
APP_VERSION = "02.03.00.70"             # ältere Version als jede aktuelle → kein „neuere Datei“-Hinweis

PRINTER = "Bambu Lab P2S 0.4 nozzle"
PROCESS = "0.20mm Standard @BBL P2S"
FILAMENTS = [  # (Profil, Filament-ID, Farbe, Bezeichnung)
    ("Bambu PETG Matte @BBL P2S 0.4 nozzle", "GFG03", "#000000", "Gehäuse (PETG Matte Schwarz 35101)"),
    ("Bambu PETG Translucent @BBL P2S 0.4 nozzle", "GFG01", "#E6E6E6", "Licht (PETG Translucent Transparent 32101)"),
]
PROCESS_CHANGES = {"wall_loops": "3", "sparse_infill_density": "20%"}
SOLID = {"sparse_infill_density": "100%"}

CAP_NAMES = ["Tor auf", "Tor zu", "Stopp", "Licht"]
CAP_POS = [((k % 2) * 32.0, (k // 2) * 20.0) for k in range(4)]   # wie kappe_pos() in der .scad


def load(stl_dir, name):
    return trimesh.load(os.path.join(stl_dir, f"gehaeuse-{name}.stl"), force="mesh", process=True)


def split_by_cap(mesh):
    """Körper einer STL den vier Kappenpositionen zuordnen."""
    groups = [[] for _ in CAP_POS]
    for body in mesh.split(only_watertight=False):
        c = body.bounds.mean(axis=0)[:2]
        k = int(np.argmin([np.hypot(c[0] - p[0], c[1] - p[1]) for p in CAP_POS]))
        groups[k].append(body)
    return [trimesh.util.concatenate(g) for g in groups]


def centered(parts):
    """Teile eines Objekts gemeinsam so verschieben, dass die Mitte (xy) im Ursprung und z min = 0 ist."""
    allv = np.vstack([p.vertices for p in parts])
    lo, hi = allv.min(axis=0), allv.max(axis=0)
    off = np.array([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
    out = []
    for p in parts:
        q = p.copy()
        q.apply_translation(off)
        out.append(q)
    return out


def build_objects(stl_dir):
    """Liefert die Platten: [(Name, [(Objektname, [(Teilname, Mesh, Filament)], (x, y), extra_cfg)])]"""
    caps = split_by_cap(load(stl_dir, "kappen"))
    syms = split_by_cap(load(stl_dir, "symbole"))

    def obj(name, parts, xy, cfg=None):
        meshes = centered([p[1] for p in parts])
        return (name, [(p[0], m, p[2]) for p, m in zip(parts, meshes)], xy, cfg or {})

    plates = []
    plates.append(("1 Testteil (zuerst drucken)", [
        obj("Testteil", [("Testteil", load(stl_dir, "test"), 1)], (118, 180)),
        obj("Testkappe", [("Kappe", load(stl_dir, "testkappe"), 2), ("Symbol", load(stl_dir, "testsymbol"), 1)],
            (118, 110), SOLID),
    ]))
    plates.append(("2 Schalterplatte", [
        obj("Schalterplatte", [("Schalterplatte", load(stl_dir, "platte"), 1)], (128, 140)),
    ]))
    plates.append(("3 Frontteil", [
        obj("Frontteil", [("Frontteil", load(stl_dir, "front"), 1)], (128, 128)),
    ]))
    plates.append(("4 Unterteil", [
        obj("Unterteil", [("Unterteil", load(stl_dir, "tray"), 1)], (110, 110)),
        obj("USB-Abdeckung", [("USB-Abdeckung", load(stl_dir, "usbdeckel"), 1)], (185, 128)),
        obj("Kabelstein unten", [("Kabelstein", load(stl_dir, "kabelstein"), 1)], (185, 100)),
        obj("Kabelleiste oben", [("Kabelleiste", load(stl_dir, "kabelleiste"), 1)], (110, 225)),
    ]))
    p5 = [obj("Diffusor", [("Diffusor", load(stl_dir, "diffusor"), 2)], (72, 140), SOLID)]
    for k in range(4):
        p5.append(obj(f"Kappe {CAP_NAMES[k]}", [("Kappe", caps[k], 2), ("Symbol", syms[k], 1)],
                      (165, 220 - k * 24), SOLID))
    plates.append(("5 Diffusor + Tastenkappen", p5))
    return plates


def plate_origin(i, count):
    v = np.sqrt(count)
    cols = int(round(v)) + (1 if v > round(v) else 0)
    stride = BED * (1 + GAP)
    return (i % cols) * stride, -(i // cols) * stride


def fmt(x):
    return f"{x:.6f}".rstrip("0").rstrip(".") if x != 0 else "0"


def mesh_xml(oid, mesh, uid):
    v = mesh.vertices
    f = mesh.faces
    out = [f'  <object id="{oid}" p:UUID="{uid}" type="model">\n   <mesh>\n    <vertices>\n']
    out += [f'     <vertex x="{fmt(a)}" y="{fmt(b)}" z="{fmt(c)}"/>\n' for a, b, c in v]
    out.append('    </vertices>\n    <triangles>\n')
    out += [f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>\n' for a, b, c in f]
    out.append('    </triangles>\n   </mesh>\n  </object>\n')
    return "".join(out)


MODEL_HEAD = ('<?xml version="1.0" encoding="UTF-8"?>\n'
              '<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
              'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
              'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" requiredextensions="p">\n')


def xml_esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def project_settings(n_plates, tower_xy):
    nf = len(FILAMENTS)
    flush = []
    for a in range(nf):
        for b in range(nf):
            flush.append("0" if a == b else ("560" if a == 0 else "180"))   # dunkel → hell braucht mehr
    cfg = {
        "from": "project",
        "name": "project_settings",
        "version": APP_VERSION,
        "printer_settings_id": PRINTER,
        "printer_model": "Bambu Lab P2S",
        "printer_variant": "0.4",
        "print_settings_id": PROCESS,
        "default_print_profile": PROCESS,
        "default_filament_profile": ["Bambu PLA Basic @BBL P2S"],
        "filament_settings_id": [f[0] for f in FILAMENTS],
        "filament_ids": [f[1] for f in FILAMENTS],
        "filament_colour": [f[2] for f in FILAMENTS],
        "filament_type": ["PETG"] * nf,
        "filament_self_index": [str(i + 1) for i in range(nf)],
        "filament_extruder_variant": ["Direct Drive Standard"] * nf,
        "filament_map": ["1"] * nf,
        "filament_map_mode": "Auto For Flush",
        "print_extruder_id": ["1"],
        "print_extruder_variant": ["Direct Drive Standard"],
        "printer_extruder_id": ["1"],
        "printer_extruder_variant": ["Direct Drive Standard"],
        "extruder_variant_list": ["Direct Drive Standard"],
        "extruder_type": ["Direct Drive"],
        "nozzle_volume_type": ["Standard"],
        "nozzle_diameter": ["0.4"],
        "printable_area": ["0x0", "256x0", "256x256", "0x256"],
        "printable_height": "256",
        "curr_bed_type": "Textured PEI Plate",
        "enable_prime_tower": "1",
        "prime_tower_width": "35",
        "wipe_tower_x": [fmt(tower_xy[0])] * n_plates,
        "wipe_tower_y": [fmt(tower_xy[1])] * n_plates,
        "flush_volumes_matrix": flush,
        "flush_volumes_vector": ["140"] * (2 * nf),
        "flush_multiplier": ["1"],
        "inherits_group": [""] * (nf + 2),
        # Je Profil die Werte, die aus dieser Datei kommen (Prozess, Filamente …, Drucker).
        # Alles andere übernimmt Bambu Studio aus dem Systemprofil.
        "different_settings_to_system": [";".join(sorted(PROCESS_CHANGES))] + ["filament_type"] * nf + ["printable_area"],
    }
    cfg.update(PROCESS_CHANGES)
    return json.dumps(cfg, indent=4, ensure_ascii=False)


def write_3mf(plates, out_path, thumbs=None):
    today = datetime.date.today().isoformat()
    n_plates = len(plates)
    files = {}
    main_objs, build_items, sub_rels, cfg_objs, cfg_plates = [], [], [], [], []
    next_id = 1
    identify = 100
    backup = 0                                       # UUIDs im Schema von Bambu Studio (Objekt-Nr. << 16 + Teil)

    for pi, (pname, objs) in enumerate(plates):
        ox, oy = plate_origin(pi, n_plates)
        inst = []
        for oname, parts, (x, y), extra in objs:
            backup += 1
            sub_path = f"/3D/Objects/object_{next_id}.model"
            sub_xml = [MODEL_HEAD, ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n']
            comps, cfg_parts = [], []
            for vi, (pname_, mesh, fil) in enumerate(parts):
                mid = next_id; next_id += 1
                sub_xml.append(mesh_xml(mid, mesh, f"{vi + (backup << 16):08x}-81cb-4c03-9d28-80fed5dfa1dc"))
                comps.append(f'    <component p:path="{sub_path}" objectid="{mid}" '
                             f'p:UUID="{vi + (backup << 16):08x}-b206-40ff-9872-83e8017abed1" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>\n')
                cfg_parts.append(
                    f'    <part id="{mid}" subtype="normal_part">\n'
                    f'      <metadata key="name" value="{xml_esc(pname_)}"/>\n'
                    f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
                    f'      <metadata key="extruder" value="{fil}"/>\n'
                    f'      <mesh_stat face_count="{len(mesh.faces)}" edges_fixed="0" degenerate_facets="0" '
                    f'facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
                    f'    </part>\n')
            sub_xml.append(' </resources>\n <build/>\n</model>\n')
            files[sub_path[1:]] = "".join(sub_xml)
            sub_rels.append(sub_path)

            oid = next_id; next_id += 1
            main_objs.append(f'  <object id="{oid}" p:UUID="{backup:08x}-61cb-4c03-9d28-80fed5dfa1dc" type="model">\n'
                             f'   <components>\n{"".join(comps)}   </components>\n  </object>\n')
            build_items.append(f'  <item objectid="{oid}" p:UUID="{oid:08x}-b1ec-4553-aec9-835e5b724bb4" '
                               f'transform="1 0 0 0 1 0 0 0 1 {fmt(ox + x)} {fmt(oy + y)} 0" printable="1"/>\n')
            faces = sum(len(m.faces) for _, m, _ in parts)
            extra_xml = "".join(f'    <metadata key="{k}" value="{v}"/>\n' for k, v in extra.items())
            cfg_objs.append(f'  <object id="{oid}">\n'
                            f'    <metadata key="name" value="{xml_esc(oname)}"/>\n'
                            f'    <metadata key="extruder" value="{parts[0][2]}"/>\n'
                            f'{extra_xml}'
                            f'    <metadata face_count="{faces}"/>\n'
                            f'{"".join(cfg_parts)}'
                            f'  </object>\n')
            inst.append(f'    <model_instance>\n'
                        f'      <metadata key="object_id" value="{oid}"/>\n'
                        f'      <metadata key="instance_id" value="0"/>\n'
                        f'      <metadata key="identify_id" value="{identify}"/>\n'
                        f'    </model_instance>\n')
            identify += 1
        thumb = ""
        if thumbs and os.path.exists(os.path.join(thumbs, f"platte-{pi + 1}.png")):
            thumb = f'    <metadata key="thumbnail_file" value="Metadata/plate_{pi + 1}.png"/>\n'
        cfg_plates.append(f'  <plate>\n'
                          f'    <metadata key="plater_id" value="{pi + 1}"/>\n'
                          f'    <metadata key="plater_name" value="{xml_esc(pname)}"/>\n'
                          f'    <metadata key="locked" value="false"/>\n'
                          f'{thumb}{"".join(inst)}'
                          f'  </plate>\n')

    meta = {
        "Application": f"BambuStudio-{APP_VERSION}",
        "BambuStudio:3mfVersion": "1",
        "Title": "Garage-Controller v1.1 – Gehäuse",
        "Designer": "phil-schneider",
        "Origin": "https://github.com/phil-schneider/garage-controller",
        "Description": "Gehäuse für den Garage-Controller (ESP32-S3, 4\"-Touch-Display, 4 beleuchtete Taster, "
                       "LED-Rahmen). 5 Platten, PETG Matte Schwarz + PETG Translucent, keine Stützen. "
                       "Anleitung: gehaeuse/DRUCKEN.md im Repo.",
        "CreationDate": today,
        "ModificationDate": today,
    }
    if thumbs and os.path.exists(os.path.join(thumbs, "platte-1.png")):
        meta["Thumbnail_Middle"] = "/Metadata/plate_1.png"
    meta_xml = "".join(f' <metadata name="{k}">{xml_esc(v)}</metadata>\n' for k, v in meta.items())
    files["3D/3dmodel.model"] = (MODEL_HEAD + meta_xml + ' <resources>\n' + "".join(main_objs) + ' </resources>\n'
                                 ' <build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">\n' + "".join(build_items) + ' </build>\n</model>\n')
    files["3D/_rels/3dmodel.model.rels"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
        + "".join(f' <Relationship Target="{p}" Id="rel-{i + 1}" '
                  'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n' for i, p in enumerate(sub_rels))
        + '</Relationships>\n')
    files["Metadata/model_settings.config"] = ('<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'
                                               + "".join(cfg_objs) + "".join(cfg_plates) + '</config>\n')
    files["Metadata/project_settings.config"] = project_settings(n_plates, (205, 20))
    files["Metadata/slice_info.config"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n  <header>\n'
        '    <header_item key="X-BBL-Client-Type" value="slicer"/>\n'
        f'    <header_item key="X-BBL-Client-Version" value="{APP_VERSION}"/>\n  </header>\n</config>\n')
    rels = ['<?xml version="1.0" encoding="UTF-8"?>\n'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
            ' <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n']
    if "Thumbnail_Middle" in meta:
        rels.append(' <Relationship Target="/Metadata/plate_1.png" Id="rel-2" '
                    'Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail"/>\n')
        rels.append(' <Relationship Target="/Metadata/plate_1.png" Id="rel-4" '
                    'Type="http://schemas.bambulab.com/package/2021/cover-thumbnail-middle"/>\n')
    rels.append('</Relationships>\n')
    files["_rels/.rels"] = "".join(rels)
    files["[Content_Types].xml"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
        ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
        ' <Default Extension="png" ContentType="image/png"/>\n'
        ' <Default Extension="gcode" ContentType="text/x.gcode"/>\n'
        '</Types>\n')

    # feste Zeitstempel → gleiche Eingabe gibt die gleiche Datei (saubere Git-Diffs)
    order = ["[Content_Types].xml", "_rels/.rels", "3D/3dmodel.model", "3D/_rels/3dmodel.model.rels"]
    order += sorted(k for k in files if k.startswith("3D/Objects/"))
    order += ["Metadata/model_settings.config", "Metadata/project_settings.config", "Metadata/slice_info.config"]
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        for name in order:
            zi = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(zi, files[name].encode("utf-8"))
        if thumbs:
            for pi in range(n_plates):
                src = os.path.join(thumbs, f"platte-{pi + 1}.png")
                if os.path.exists(src):
                    zi = zipfile.ZipInfo(f"Metadata/plate_{pi + 1}.png", date_time=(2026, 1, 1, 0, 0, 0))
                    z.writestr(zi, open(src, "rb").read())


def check_layout(plates):
    ok = True
    for pname, objs in plates:
        boxes = []
        for oname, parts, (x, y), _ in objs:
            v = np.vstack([m.vertices for _, m, _ in parts])
            lo, hi = v.min(axis=0)[:2] + (x, y), v.max(axis=0)[:2] + (x, y)
            if lo.min() < 2 or hi.max() > BED - 2:
                print(f"!! {pname}: {oname} ragt über das Bett ({lo}, {hi})"); ok = False
            for on, blo, bhi in boxes:
                if (lo < bhi + 3).all() and (blo < hi + 3).all():
                    print(f"!! {pname}: {oname} überlappt {on}"); ok = False
            boxes.append((oname, lo, hi))
        print(f"   {pname}: {', '.join(o[0] for o in objs)}")
    return ok


if __name__ == "__main__":
    stl_dir, out = sys.argv[1], sys.argv[2]
    thumbs = sys.argv[3] if len(sys.argv) > 3 else None
    plates = build_objects(stl_dir)
    if not check_layout(plates):
        sys.exit(1)
    write_3mf(plates, out, thumbs)
    print(f"geschrieben: {out} ({os.path.getsize(out) / 1e6:.1f} MB)")
