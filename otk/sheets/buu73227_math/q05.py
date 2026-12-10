"""ข้อ 5 — lim_{x→4} f จากกราฟ: both sides approach the open dot (4, 1), so 1 (the filled dot f(4) = 2 does not matter).

The graph is modelled from the transcript's description (``_graph``); ``solve`` reads the limit off the formulas, ``check``
evaluates the model. Variants move the open dot (−4, L) and the filled dot f(4).
"""

from ._graph import limits, limits_numeric

PARAMS = {"left": 1.0, "point": 2.0}
ANSWER = 1.0
VARIANTS = [{"left": -2.0}, {"point": 1.0}, {"left": 3.0, "point": -1.0}]
TOL = 1e-6
NOTE = "Read from the printed graph; the solver models the graph from the transcript's description of it."


def solve(left=1.0, point=2.0):
    return limits(left, point)[0]


def check(left=1.0, point=2.0):
    return limits_numeric(left, point)[0]
