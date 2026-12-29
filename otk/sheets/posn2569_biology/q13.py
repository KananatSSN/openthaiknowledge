"""Q13: what makes simple diffusion supply a cell faster? A larger surface for its volume (ก).
The generator shows eight unit cubes arranged four ways, so the volume stays the same."""

from fractions import Fraction
from itertools import product

BLOCKS = {"cube": ((2, 2, 2), 1), "slab": ((4, 2, 1), 1), "rod": ((8, 1, 1), 1), "separate": ((1, 1, 1), 8)}


def ratio(part):
    (w, d, h), pieces = BLOCKS[part]
    return Fraction(2 * (w * d + d * h + w * h) * pieces, w * d * h * pieces)


def solve(case="fastest", parts=("cube", "slab", "rod", "separate")):
    ratios = [ratio(part) for part in parts]
    target = {"fastest": max(ratios), "slowest": min(ratios)}.get(case, case)
    return "ABCD"[ratios.index(target)]


def check(case="fastest", parts=("cube", "slab", "rod", "separate")):
    """Count the open faces of the eight unit cubes one by one."""
    faces = {}
    for mark, part in zip("ABCD", parts):
        size, pieces = BLOCKS[part]
        cells = set(product(*map(range, size)))
        steps = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
        faces[mark] = pieces * sum(tuple(a + b for a, b in zip(cell, step)) not in cells for cell in cells for step in steps)
    ranked = sorted(faces, key=faces.get)
    if case in ("fastest", "slowest"):
        return ranked[-1 if case == "fastest" else 0]
    return next(mark for mark in ranked if faces[mark] == 8 * case)


PARAMS = {"case": "fastest", "parts": ("cube", "slab", "rod", "separate")}
VARIANTS = [{"case": c, "parts": ("rod", "cube", "separate", "slab")} for c in ("slowest", 3.5, 4.25)]
ANSWER = solve(**PARAMS)
