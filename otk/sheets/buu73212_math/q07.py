"""ข้อ 7 — lim_{x→−1} f(x) จากกราฟ: the left side approaches 2, the right side −1, so ไม่มีลิมิต.

The graph is modelled from the transcript's description (``_graph``); ``solve`` reads the limit off the pieces' formulas,
``check`` evaluates the model next to the point. Variants move the open dot (−1, L) and the filled dot f(1).
"""

from ._graph import limits, limits_numeric

PARAMS = {"left_top": 2.0, "point": 2.0}
ANSWER = "DNE"
VARIANTS = [{"left_top": 0.5}, {"point": 3.0}, {"left_top": 4.0, "point": -1.0}]
TOL = 1e-6
NOTE = "Read from the printed graph; the solver models the graph from the transcript's description of it."


def solve(left_top=2.0, point=2.0):
    return limits(left_top, point)[2]


def check(left_top=2.0, point=2.0):
    return limits_numeric(left_top, point)[2]
