"""ข้อ 2 — x = t², y = 2t + 1: t = (y − 1)/2, so x = (1/4)(y − 1)², a parabola opening right with vertex (0, 1).

A sketch with no printed answer; recorded as ((vertex), coefficient) = ((0, 1), 1/4) (buu73218 ``_para``).
"""

from otk.sheets.buu73218_math._para import features, features_numeric

PARAMS = {"p": 1.0, "q": 0.0, "r": 1.0, "s": 2.0}
ANSWER = ((0.0, 1.0), 0.25)
VARIANTS = [{"s": 1.0}, {"q": -2.0}, {"p": 3.0, "r": -1.0}]
TOL = 1e-7
NOTE = "A sketch, with no printed answer; recorded as the parabola's vertex and coefficient."


def solve(p=1.0, q=0.0, r=1.0, s=2.0):
    return features(p, q, r, s)


def check(p=1.0, q=0.0, r=1.0, s=2.0):
    return features_numeric(p, q, r, s)
