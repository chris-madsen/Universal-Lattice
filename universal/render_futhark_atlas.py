"""Render the 24-rune experimental atlas agreed in the 2026-11-28 review.

Run from any directory:
    python universal/render_futhark_atlas.py
    python universal/render_futhark_atlas.py --output-dir /tmp/rune-atlas

Requires matplotlib. The frozen coordinate and ownership data reproduce the
reviewed drawings. The two symmetry-extension segments have unverified 4D
ownership; no reviewed rune uses them. These glyphs are the reviewed
reconstruction, not a transcription of the author's unavailable original code.
"""
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


NODES = [(x, y) for x in range(3) for y in (0, 1, 1.5, 2, 3)]

# Snapshot of universal/out/layer_contributions.json, plus the 55-line extension.
LAYERS = {
    "T1": [(0,1),(0,4),(1,2),(1,10),(2,3),(2,6),(3,4),(3,7),
           (4,13),(5,6),(5,9),(6,7),(7,8),(7,11),(8,9),(8,12),
           (10,11),(10,14),(11,12),(12,13),(13,14)],
    "T2": [(0,7),(0,11),(1,7),(2,8),(2,9),(3,14),(5,12),(6,12),
           (7,13),(7,14)],
    "C16": [(0,6),(0,12),(1,5),(1,8),(1,12),(2,10),(2,13),(2,14),
            (3,6),(3,9),(4,8),(4,12),(5,11),(6,10),(6,13),
            (8,11),(8,14),(9,13)],
    "T1+T2": [(2,5),(4,7),(7,10),(9,12)],
    "extension": [(2,11),(3,12)],
}
COLORS = {
    "T1": "#00008B", "T2": "#8B0000", "C16": "#8B008B",
    "T1+T2": "#FF00FF", "extension": "#CE70C4",
}

# The agreed drawings, in Futhark order. Do not normalize the width.
AETTS = (
    {
        "Fehu": [(0,4),(1,7),(7,13),(3,14)],
        "Uruz": [(0,4),(4,13),(10,11),(11,12),(12,13)],
        "Thurisaz": [(0,4),(3,7),(1,7)],
        "Ansuz": [(0,4),(4,13),(3,7),(7,11)],
        "Raidho": [(0,4),(4,13),(1,7),(7,13),(1,10)],
        "Kenaz": [(7,10),(7,14)],  # Full height; right half of Gebo.
        "Gebo": [(0,7),(7,14),(4,7),(7,10)],
        "Wunjo": [(0,4),(4,13),(1,7),(7,13)],
    },
    {
        "Hagalaz": [(0,4),(10,14),(3,7),(7,11)],
        "Nauthiz": [(5,9),(3,7),(7,11)],
        "Isa": [(5,9)],
        "Jera": [(3,9),(3,6),(8,11),(5,11)],
        "Eihwaz": [(5,9),(9,13),(1,5)],
        "Perthro": [(0,4),(4,8),(8,14),(0,6),(6,10)],
        "Algiz": [(5,9),(4,7),(7,14)],  # Full central stave.
        "Sowilo": [(0,11),(3,7),(7,11),(3,14)],
    },
    {
        "Tiwaz": [(5,9),(3,9),(9,13)],
        "Berkano": [(0,4),(4,8),(2,8),(2,6),(0,6)],
        "Ehwaz": [(0,4),(10,14),(4,7),(7,14)],
        "Mannaz": [(0,4),(10,14),(4,8),(8,11),(1,8),(8,14)],
        "Laguz": [(0,4),(4,13)],
        "Ingwaz": [(4,12),(2,14),(0,12),(2,10)],  # Four extended ears.
        "Dagaz": [(0,4),(10,14),(0,7),(7,14),(4,7),(7,10)],
        "Othala": [(3,9),(3,6),(6,13),(9,13),(0,6),(6,10)],
    },
)
FILENAMES = (
    "first_aett_lattice55_updated",
    "second_aett_lattice55",
    "third_aett_lattice55_v3",
)


def edge_key(edge):
    return tuple(sorted(edge))


OWNER = {edge_key(e): layer for layer, edges in LAYERS.items() for e in edges}


def validate():
    """Reject geometry drift before rendering."""
    assert len(NODES) == 15
    assert len(OWNER) == sum(map(len, LAYERS.values())) == 55
    assert all(0 <= a < b < len(NODES) for a, b in OWNER)
    assert all(NODES[a][1] != NODES[b][1] for a, b in OWNER)
    assert tuple(map(len, AETTS)) == (8, 8, 8)
    runes = {name: edges for aett in AETTS for name, edges in aett.items()}
    assert len(runes) == 24
    for name, edges in runes.items():
        assert all(edge_key(e) in OWNER for e in edges), name
        assert all(OWNER[edge_key(e)] != "extension" for e in edges), name
        ys = [NODES[i][1] for e in edges for i in e]
        assert min(ys) == 0 and max(ys) == 3, name
    assert all(OWNER[edge_key(e)] != "C16"
               for edges in AETTS[0].values() for e in edges)
    assert set(runes["Kenaz"]) < set(runes["Gebo"])
    assert set(runes["Mannaz"]) != set(runes["Dagaz"])
    assert all(OWNER[edge_key(e)] == "C16" for e in runes["Ingwaz"])
    assert all(OWNER[edge_key(e)] == "C16" for e in runes["Mannaz"][2:])


def draw_rune(ax, edges):
    """Draw the gray 55-segment scaffold and the colored rune overlay."""
    for a, b in OWNER:
        ax.plot(*zip(NODES[a], NODES[b]), color="#D1D1D1", lw=0.8,
                solid_capstyle="round", zorder=1)
    ax.scatter(*zip(*NODES), s=9, color="#BCBCBC", zorder=2)
    for a, b in edges:
        ax.plot(*zip(NODES[a], NODES[b]), color=COLORS[OWNER[edge_key((a,b))]],
                lw=3, solid_capstyle="round", zorder=3)
    ax.set_aspect("equal")
    ax.set_xlim(-0.18, 2.18)
    ax.set_ylim(-0.18, 3.18)
    ax.axis("off")


def render_aett(runes, start, filename, output_dir, dpi=250):
    fig, axs = plt.subplots(2, 4, figsize=(12, 9.5), facecolor="white")
    try:
        for i, (ax, (name, edges)) in enumerate(zip(axs.flat, runes.items()), start):
            draw_rune(ax, edges)
            ax.set_title(f"{i}. {name}", fontsize=15, pad=9, fontweight="medium")
        fig.subplots_adjust(left=0.025, right=0.975, bottom=0.07, top=0.96,
                            wspace=0.15, hspace=0.22)
        fig.legend(
            handles=[Line2D([0], [0], color=COLORS[k], lw=3, label=label)
                     for k, label in (("T1", "T₁"), ("T2", "T₂"),
                                      ("T1+T2", "T₁ ∩ T₂"), ("C16", "16-cell"))],
            loc="lower center", ncol=4, frameon=False, fontsize=12,
            bbox_to_anchor=(0.5, 0.012),
        )
        for suffix in ("png", "svg"):
            path = output_dir / f"{filename}.{suffix}"
            fig.savefig(path, dpi=dpi, facecolor="white")
            print(path)
    finally:
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path,
                        default=Path(__file__).resolve().parent / "out" / "rune_atlas")
    parser.add_argument("--dpi", type=int, default=250)
    args = parser.parse_args()
    if args.dpi <= 0:
        parser.error("--dpi must be positive")
    validate()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for i, (runes, filename) in enumerate(zip(AETTS, FILENAMES)):
        render_aett(runes, 8*i+1, filename, args.output_dir, args.dpi)


if __name__ == "__main__":
    main()
