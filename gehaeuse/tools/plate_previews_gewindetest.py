#!/usr/bin/env python3
"""Zeichnet die Platte des Gewindetests (gleiche Anordnung wie make_3mf_gewindetest.py) als PNG.

Aufruf: python3 plate_previews.py <stl-ordner> <ausgabe-ordner>
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_3mf_gewindetest import BED, FILAMENTS, build_objects  # noqa: E402

LIGHT = np.array([-0.4, -0.6, 0.7]) / np.linalg.norm([-0.4, -0.6, 0.7])


def shade(hex_colour, normals):
    rgb = np.array([int(hex_colour[i:i + 2], 16) for i in (1, 3, 5)]) / 255.0
    k = 0.45 + 0.55 * np.clip(normals @ LIGHT, 0, 1)
    return np.clip(rgb[None, :] * k[:, None] + 0.04, 0, 1)


def draw(pname, objs, path):
    fig = plt.figure(figsize=(6, 6), dpi=100)
    ax = fig.add_subplot(111, projection="3d")
    ax.computed_zorder = False
    bed = [[(0, 0, 0), (BED, 0, 0), (BED, BED, 0), (0, BED, 0)]]
    ax.add_collection3d(Poly3DCollection(bed, facecolor="#c9ccd3", edgecolor="#b5b8bf", linewidth=0.6, zorder=0))
    for _, parts, (x, y), _ in objs:
        for _, mesh, fil in parts:
            tri = mesh.vertices[mesh.faces] + np.array([x, y, 0.02 * fil])
            col = shade(FILAMENTS[fil - 1][2], mesh.face_normals)
            ax.add_collection3d(Poly3DCollection(tri, facecolors=col, edgecolor="none", zorder=1))
    ax.set_xlim(0, BED); ax.set_ylim(0, BED); ax.set_zlim(0, BED / 3)
    ax.set_box_aspect((1, 1, 1 / 3))
    ax.view_init(elev=48, azim=-62)
    ax.set_axis_off()
    fig.subplots_adjust(0, 0, 1, 1)
    fig.text(0.5, 0.95, pname, ha="center", fontsize=13)
    fig.savefig(path, dpi=100, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    stl_dir, out = sys.argv[1], sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for i, (pname, objs) in enumerate(build_objects(stl_dir)):
        p = os.path.join(out, f"platte-{i + 1}.png")
        draw(pname, objs, p)
        print("  ", p)
