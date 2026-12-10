"""ข้อ 6 — lim_{x→∞} f จากกราฟ: the curve falls without bound, so −∞.

The graph is modelled from the transcript's description (``_graph``); ``solve`` reads the limit off the formulas, ``check``
evaluates the model. Variants move the open dot (−4, L) and the filled dot f(4).
"""

from ._graph import limits, limits_numeric

PARAMS = {"left": 1.0, "point": 2.0}
ANSWER = "-inf"
VARIANTS = [{"left": -2.0}, {"point": 1.0}, {"left": 3.0, "point": -1.0}]
TOL = 1e-6
NOTE = "Read from the printed graph; the solver models the graph from the transcript's description of it."


def solve(left=1.0, point=2.0):
    return limits(left, point)[1]


def check(left=1.0, point=2.0):
    return limits_numeric(left, point)[1]
