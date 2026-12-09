"""ข้อ 1 — กราฟของ y = |x − 3| + 1: a V with vertex (3, 1), above the x-axis (no x-intercepts), y-intercept 4.

A sketch with no printed answer; recorded as (vertex, x-intercepts, y-intercept) (buu73218 ``_abs``).
"""

from otk.sheets.buu73218_math._abs import features, features_numeric

PARAMS = {"a": 1.0, "b": 3.0, "c": 1.0}
ANSWER = ((3.0, 1.0), (), 4.0)
VARIANTS = [{"c": -1.0}, {"b": -2.0}, {"a": 2.0, "c": 0.5}]
TOL = 1e-7
NOTE = "A sketch, with no printed answer; recorded as its vertex, x-intercepts and y-intercept."


def solve(a=1.0, b=3.0, c=1.0):
    return features(a, b, c)


def check(a=1.0, b=3.0, c=1.0):
    return features_numeric(a, b, c)
