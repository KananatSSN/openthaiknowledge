"""ข้อ 11.3 — horizontal figure-eight (lemniscate) through the origin: two lobes along the x-axis: option 2, r² = 9cos 2θ.

The answer is the tuple of options whose signature (lobes, tips on an axis, greatest extent) matches the figure's, as described
by the transcriber (``_polar``): ``solve`` from the formulas, ``check`` by sampling each curve.
"""

from ._polar import matches

PARAMS = {"target": (2, 2, "x-sym")}
ANSWER = (2,)
VARIANTS = [{"target": (1, 1, "+x")}, {"target": (16, 4, "all")}, {"target": (2, 2, "-y")}]
NOTE = "A graph-matching item; the figure is encoded by the transcriber's description of it."


def solve(target=(2, 2, "x-sym")):
    return matches(target)


def check(target=(2, 2, "x-sym")):
    return matches(target, numeric=True)
