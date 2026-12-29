"""Faults in meiosis and anaphase, places of genes, a gene's parts, DNA per cell and stalled forks.

Drawn with the illustration kit from ``otk.sets._support.chromosome_diagrams``. Every
picture is original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .cell_pictures import MATERNAL, PATERNAL, _cell, _chromosome, _pulled, _spindle
from .illustration import LEADER, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

THIRD = "#3f9d6b"
OLD, NEW, RUNG = "#3f63a8", "#c9443c", "#b4bfd0"


def _rod(c: Canvas, x: float, y: float, length: float, colour: str, width: float = 13) -> None:
    """One unreplicated chromosome."""
    h = length / 2
    c.tube(smooth([(x - 3, y - h), (x + 2, y - h * 0.2), (x - 2, y + h)]), width, colour, depth=8)
    c.shape(ellipse(x + 2, y - h * 0.2, width * 0.46, width * 0.46), mix(colour, "#101820", 0.45), depth=3)


# ---- Q21: gametes when chromosomes fail to part -----------------------------

def make_meiosis_faults(spec) -> Path:
    from otk.sets._support.chromosome_diagrams import MEIOSES
    c = Canvas(1200, 830)
    corners = _panels(c)
    line = "#8b98a6"
    for part, (px, py) in zip(spec.parts, corners):
        xs = [px + 82 + 137 * k for k in range(4)]
        y = py + 268
        mids = [(xs[0] + xs[1]) / 2, (xs[2] + xs[3]) / 2]
        top = (sum(mids) / 2, py + 54)
        for m, pair in zip(mids, (xs[:2], xs[2:])):
            c.line([top, (m, py + 122)], 5, line)
            for x in pair:
                c.arrow([(m, py + 122), (x + (m - x) * 0.12, y - 78)], 5, line, 20)
            c.solid(ellipse(m, py + 122, 25, 25), "#fdeedd", depth=12, edge="#c08a5c", width=2.4)
        c.solid(ellipse(*top, 32, 32), "#fdeedd", depth=14, edge="#c08a5c", width=2.6)
        for x, counts in zip(xs, MEIOSES[part]):
            c.solid(ellipse(x, y, 64, 68), "#fdeedd", depth=20, shadow=5, edge="#c08a5c", width=2.6, shade=0.14)
            rods = [(size, colour) for n, size, colour in zip(counts, (74, 52, 32), (MATERNAL, PATERNAL, THIRD)) for _ in range(n)]
            for k, (size, colour) in enumerate(rods):
                _rod(c, x + (21 if len(rods) < 5 else 18) * (k - (len(rods) - 1) / 2), y, size, colour, 12)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q22: where two genes lie -----------------------------------------------

def make_linked_genes(spec) -> Path:
    from otk.sets._support.chromosome_diagrams import GENE_PLACES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        rods = GENE_PLACES[part]
        four = len(rods) == 4
        for k, genes in enumerate(rods):
            x = px + ((150, 262, 392, 504)[k] if four else (242, 392)[k]) + 10
            half = 142 if not four or k < 2 else 88
            y, colour = py + 198, (MATERNAL, PATERNAL)[k % 2]
            c.tube([(x, y - half), (x, y + half)], 34, colour, depth=18, shadow=4)
            c.shape(ellipse(x, y - half * 0.1, 20, 11), mix(colour, "#101820", 0.4), depth=5)
            for allele, place in genes:
                gy = y - half + 2 * half * place
                c.solid(rounded(x - 21, gy - 9, x + 21, gy + 9, 5), "#ffe27a", depth=5, width=2)
                c.text(x - 44, gy, allele, 31)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q23: anaphase with something wrong -------------------------------------

def make_anaphase_faults(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 306, py + 196
        _cell(c, x, y, 206, 170)
        _spindle(c, x, y, 144, 150)
        for cx, size, colour in ((x - 98, 46, PATERNAL), (x + 98, 34, THIRD)):
            for pole in (-1, 1):
                _pulled(c, cx, y + pole * 84, size, colour, pole)
        if part == "normal":
            for pole in (-1, 1):
                _pulled(c, x, y + pole * 84, 42, MATERNAL, pole)
        elif part == "no_centromere":
            for dy in (-15, 15):
                c.tube(smooth([(x - 46, y + dy + 5), (x - 14, y + dy - 4), (x + 16, y + dy + 5), (x + 46, y + dy - 4)]), 13, MATERNAL, depth=8)
        elif part == "two_centromeres":
            for side in (-1, 1):
                path = smooth([(x + 26 * side, y - 58), (x + 9 * side, y - 90), (x + 7 * side, y - 40), (x + 9 * side, y), (x + 7 * side, y + 40),
                               (x + 9 * side, y + 90), (x + 26 * side, y + 58)])
                c.tube(path, 12, MATERNAL, depth=8)
                for pole in (-1, 1):
                    c.shape(ellipse(x + 9 * side, y + pole * 90, 6.5, 6.5), mix(MATERNAL, "#101820", 0.45), depth=4)
        else:
            for side in (-1, 1):
                _pulled(c, x + 23 * side, y - 84, 42, MATERNAL, -1)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q24: a gene and what is made from it -----------------------------------

def make_gene_map(spec) -> Path:
    c = Canvas(1200, 700)
    x0, x1 = 60, 1140
    zones = {"promoter": (150, 330, "#e0a43a"), "start_codon": (450, 500, "#3f9d6b"), "coding": (500, 900, "#6b97d0"),
             "stop_codon": (900, 950, "#c9443c")}
    for dy, colour in ((-24, OLD), (24, OLD)):
        c.tube([(x0, 210 + dy), (x1, 210 + dy)], 15, colour, depth=9)
    for k in range(46):
        x = x0 + 14 + 23.4 * k
        c.line([(x, 194), (x, 226)], 4, RUNG)
    for a, b, colour in zones.values():
        c.solid(rounded(a, 172, b, 248, 9), colour, depth=20, shadow=4, width=2.4)
    c.text(76, 156, "DNA", 27)
    # The polymerase waits on the promoter and copies to the right.
    c.solid(smooth([(176, 170), (170, 96), (236, 66), (308, 96), (316, 170), (246, 186)], True), "#a583c7", depth=28, shadow=5, width=2.4)
    c.text(243, 126, "RNA pol", 21, "#ffffff")
    c.arrow([(400, 172), (400, 124), (492, 124)], 6, LEADER, 26)
    c.arrow([(700, 270), (700, 358)], 8, LEADER, 30)
    c.text(330, 404, "mRNA", 27)
    c.tube([(400, 404), (1030, 404)], 15, "#d98a3f", depth=9)
    for a, b, name in ((450, 500, "start_codon"), (900, 950, "stop_codon")):
        c.solid(rounded(a, 386, b, 422, 7), zones[name][2], depth=9, width=2)
    c.solid(ellipse(590, 372, 58, 36), "#b9b0cf", depth=26, shadow=3)
    c.solid(ellipse(590, 424, 46, 20), "#8f83b0", depth=16)
    c.arrow([(700, 456), (700, 540)], 8, LEADER, 30)
    c.text(390, 596, "Protein", 27)
    for k in range(17):
        c.solid(ellipse(480 + 27 * k, 596 + 15 * math.sin(k * 0.95), 17, 17), "#6b97d0" if k % 3 else "#8fb7e6", depth=12, width=1.8)
    tips = {"promoter": 243, "start_codon": 475, "coding": 700, "stop_codon": 925}
    for i, part in enumerate(spec.parts):
        x = tips[part]
        c.label((x, 232), (x, 308) if part != "coding" else (790, 308), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q25: DNA in the cells on the way to a sperm ----------------------------

def make_dna_amounts(spec) -> Path:
    c = Canvas(1200, 520)
    y, xs = 214, {"dividing": 160, "primary": 484, "secondary": 768, "sperm": 1024}
    _cell(c, xs["dividing"], y, 132, 152)
    _spindle(c, xs["dividing"], y, 126, 84)
    _cell(c, xs["primary"], y, 124, 124)
    _cell(c, xs["secondary"], y, 92, 92)
    colours = ((MATERNAL, 46), (PATERNAL, 46), (MATERNAL, 28), (PATERNAL, 28))
    for k, (colour, size) in enumerate(colours):
        for pole in (-1, 1):
            _pulled(c, xs["dividing"] - 72 + 48 * k, y + pole * 72, size, colour, pole)
    for x, colour, size in ((-72, MATERNAL, 96), (-30, PATERNAL, 96), (30, MATERNAL, 58), (72, PATERNAL, 58)):
        _chromosome(c, xs["primary"] + x, y, size, colour)
    for x, colour, size in ((-26, MATERNAL, 92), (28, PATERNAL, 56)):
        _chromosome(c, xs["secondary"] + x, y, size, colour)
    sx = xs["sperm"]
    c.tube(smooth([(sx, y + 54), (sx - 16, y + 100), (sx + 14, y + 146), (sx - 12, y + 190)]), 9, "#6f93bd", depth=5)
    c.solid(smooth([(sx, y - 84), (sx + 52, y - 34), (sx + 40, y + 34), (sx, y + 60), (sx - 40, y + 34), (sx - 52, y - 34)], True),
            "#a9c4e4", depth=28, shadow=5, width=2.6)
    c.solid(ellipse(sx, y - 10, 38, 48), "#eef5fc", depth=12, width=2, edge="#6f93bd", shade=0.12)
    _rod(c, sx - 13, y - 10, 62, MATERNAL, 13)
    _rod(c, sx + 15, y - 10, 40, PATERNAL, 13)
    for a, b in ((302, 350), (612, 664), (872, 958)):
        c.arrow([(a, y), (b, y)], 9, LEADER, 32)
    for x, words in ((326, "S"), (638, "I"), (914, "II")):
        c.text(x, y - 38, words, 28, "#54606e")
    for i, part in enumerate(spec.parts):
        c.badge(xs[part] + (58 if part == "sperm" else 0), 440, str(i + 1), 31)
    return c.save(spec.asset_id)


# ---- Q26: a fork with one enzyme missing ------------------------------------

def make_fork_faults(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 206
        shut = part == "no_helicase"
        fork = px + 330

        def strand(side):
            if shut:
                return [(px + 40, y + 22 * side), (px + 540, y + 22 * side)]
            return smooth([(px + 40, y + 108 * side), (px + 150, y + 106 * side), (px + 240, y + 84 * side), (fork, y + 22 * side),
                           (px + 430, y + 22 * side), (px + 540, y + 22 * side)], steps=30)
        for x in range(int(px + 56 if shut else fork + 14), int(px + 536), 19):
            c.line([(x, y - 16), (x, y + 16)], 4.5, RUNG)
        if part in ("no_ligase", "complete"):
            for side in (-1, 1):
                path = [p for p in strand(side) if p[0] < px + 262]
                inner = [(a, b - 40 * side) for a, b in path]
                for (a, b), (d, e) in zip(path[::4], inner[::4]):
                    c.line([(a, b), (d, e)], 4.5, RUNG)
                runs = [inner]
                if side == 1 and part == "no_ligase":
                    runs = [[p for p in inner if lo <= p[0] - px <= hi] for lo, hi in ((38, 98), (116, 176), (194, 262))]
                for run in runs:
                    c.tube(run, 14, NEW, depth=8)
        for side in (-1, 1):
            c.tube(strand(side), 15, OLD, depth=9)
    _letters(c, corners)
    return c.save(spec.asset_id)
