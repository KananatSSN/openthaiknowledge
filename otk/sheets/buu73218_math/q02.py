"""ข้อ 2 — x = 2t² + 1, y = t − 2: eliminating t gives x = 2(y + 2)² + 1, a parabola opening to the right with vertex (1, −2).

A sketch with no printed answer; the item records (vertex, coefficient in x = a(y − k)² + h) = ((1, −2), 2) (``_para``).
"""

from ._para import features, features_numeric

PARAMS = {"p": 2.0, "q": 1.0, "r": -2.0}
ANSWER = ((1.0, -2.0), 2.0)
VARIANTS = [{"p": -1.0}, {"q": 3.0}, {"r": 0.5, "p": 0.5}]
TOL = 1e-7
NOTE = "A sketch, with no printed answer; recorded as the parabola's vertex and coefficient."


def solve(p=2.0, q=1.0, r=-2.0):
    return features(p, q, r)


def check(p=2.0, q=1.0, r=-2.0):
    return features_numeric(p, q, r)
