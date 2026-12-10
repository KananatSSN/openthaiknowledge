"""ข้อ 11.4 — circle above the x-axis touching it at the origin: one lobe, extending upwards: option 8, r = 4sin θ.

The answer is the tuple of options whose signature (lobes, tips on an axis, greatest extent) matches the figure's, as described
by the transcriber (``_polar``): ``solve`` from the formulas, ``check`` by sampling each curve.
"""

from ._polar import matches

PARAMS = {"target": (1, 1, "+y")}
ANSWER = (8,)
VARIANTS = [{"target": (1, 1, "+x")}, {"target": (16, 4, "all")}, {"target": (2, 2, "-y")}]
NOTE = "A graph-matching item; the figure is encoded by the transcriber's description of it."


def solve(target=(1, 1, "+y")):
    return matches(target)


def check(target=(1, 1, "+y")):
    return matches(target, numeric=True)
