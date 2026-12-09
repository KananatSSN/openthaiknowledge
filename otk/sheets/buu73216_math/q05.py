"""ข้อ 5 — lim_{x→−3⁺} f จากกราฟ: the curve rises along the dashed asymptote x = −3, so ∞.

The graph is modelled from the transcript's description (``_graph``); ``solve`` reads the limit off the formulas, ``check``
evaluates the model next to the point. Variants move the open dot (2, L) and the filled dot f(2).
"""

from ._graph import limits, limits_numeric

PARAMS = {"top": 3.0, "point": -2.0}
ANSWER = "inf"
VARIANTS = [{"top": 1.0}, {"point": 0.5}, {"top": 5.0, "point": -4.0}]
TOL = 1e-6
NOTE = "Read from the printed graph; the solver models the graph from the transcript's description of it."


def solve(top=3.0, point=-2.0):
    return limits(top, point)[2]


def check(top=3.0, point=-2.0):
    return limits_numeric(top, point)[2]
