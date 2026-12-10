"""ข้อ 4 — lim_{x→2⁺} f จากกราฟ: the ray starts at the filled dot (2, −2), so −2.

The graph is modelled from the transcript's description (``_graph``); ``solve`` reads the limit off the formulas, ``check``
evaluates the model next to the point. Variants move the open dot (2, L) and the filled dot f(2).
"""

from ._graph import limits, limits_numeric

PARAMS = {"top": 3.0, "point": -2.0}
ANSWER = -2.0
VARIANTS = [{"top": 1.0}, {"point": 0.5}, {"top": 5.0, "point": -4.0}]
TOL = 1e-6
NOTE = "Read from the printed graph; the solver models the graph from the transcript's description of it."


def solve(top=3.0, point=-2.0):
    return limits(top, point)[1]


def check(top=3.0, point=-2.0):
    return limits_numeric(top, point)[1]
