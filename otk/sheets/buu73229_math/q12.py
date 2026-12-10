"""ข้อ 12 — กราฟของ f = (x² − 2x)/(x² − 1): crosses the x-axis at 0 and 2 and the y-axis at 0, with the asymptotes of ข้อ 11.

A sketch with no printed answer; recorded as (x-intercepts, y-intercept) (``_rat``).
"""

from ._rat import features, features_numeric

PARAMS = {"p": -2.0}
ANSWER = ((0.0, 2.0), 0.0)
VARIANTS = [{"p": 3.0}, {"p": 0.5}, {"p": -4.0}]
TOL = 1e-6
NOTE = "A sketch, with no printed answer; recorded as its intercepts."


def solve(p=-2.0):
    return features(p)[3:]


def check(p=-2.0):
    return features_numeric(p)[3:]
