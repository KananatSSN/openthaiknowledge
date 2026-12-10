"""ข้อ 11.5 — eight-petal rose with no petal along either axis: option 6, r = sin 4θ.

The answer is the tuple of options whose signature (lobes, tips on an axis, greatest extent) matches the figure's, as described
by the transcriber (``_polar``): ``solve`` from the formulas, ``check`` by sampling each curve.
"""

from ._polar import matches

PARAMS = {"target": (8, 0, "all")}
ANSWER = (6,)
VARIANTS = [{"target": (1, 1, "+x")}, {"target": (16, 4, "all")}, {"target": (2, 2, "-y")}]
NOTE = "A graph-matching item; the figure is encoded by the transcriber's description of it."


def solve(target=(8, 0, "all")):
    return matches(target)


def check(target=(8, 0, "all")):
    return matches(target, numeric=True)
