"""ข้อ 1 — กราฟของ y = |2x − 4| − 1: a V with vertex (2, −1), crossing the x-axis at x = 3/2 and 5/2, the y-axis at 3.

A sketch with no printed answer; the item records its key features (vertex, x-intercepts, y-intercept) (``_abs``).
"""

from ._abs import features, features_numeric

PARAMS = {"a": 2.0, "b": 4.0, "c": -1.0}
ANSWER = ((2.0, -1.0), (1.5, 2.5), 3.0)
VARIANTS = [{"c": 2.0}, {"b": -2.0}, {"a": 1.0, "c": -3.0}]
TOL = 1e-7
NOTE = "A sketch, with no printed answer; recorded as its vertex, x-intercepts and y-intercept."


def solve(a=2.0, b=4.0, c=-1.0):
    return features(a, b, c)


def check(a=2.0, b=4.0, c=-1.0):
    return features_numeric(a, b, c)
