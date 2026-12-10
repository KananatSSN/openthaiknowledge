"""ข้อ 4 — y = t − 1, x = t²: t = y + 1, so x = (y + 1)², a parabola opening right with vertex (0, −1).

A sketch with no printed answer; recorded as (vertex, coefficient) = ((0, −1), 1) (buu73218 ``_para``).
"""

from otk.sheets.buu73218_math._para import features, features_numeric

PARAMS = {"p": 1.0, "q": 0.0, "r": -1.0}
ANSWER = ((0.0, -1.0), 1.0)
VARIANTS = [{"p": 2.0}, {"q": 3.0}, {"r": 2.0, "p": -1.0}]
TOL = 1e-7
NOTE = "A sketch, with no printed answer; recorded as the key features that fix it."


def solve(p=1.0, q=0.0, r=-1.0):
    return features(p, q, r)


def check(p=1.0, q=0.0, r=-1.0):
    return features_numeric(p, q, r)
