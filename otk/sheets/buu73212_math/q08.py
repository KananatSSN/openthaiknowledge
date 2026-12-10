"""ข้อ 8 — lim_{x→−∞} f(x) จากกราฟ: the curve approaches its horizontal asymptote y = −1.

The graph is modelled from the transcript's description (``_graph``); ``solve`` reads the limit off the pieces' formulas,
``check`` evaluates the model next to the point. Variants move the open dot (−1, L) and the filled dot f(1).
"""

from ._graph import limits, limits_numeric

PARAMS = {"left_top": 2.0, "point": 2.0}
ANSWER = -1.0
VARIANTS = [{"left_top": 0.5}, {"point": 3.0}, {"left_top": 4.0, "point": -1.0}]
TOL = 1e-6
NOTE = "Read from the printed graph; the solver models the graph from the transcript's description of it."


def solve(left_top=2.0, point=2.0):
    return limits(left_top, point)[3]


def check(left_top=2.0, point=2.0):
    return limits_numeric(left_top, point)[3]
