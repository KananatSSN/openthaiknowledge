"""ข้อ 9 — 2 arctan ½ = arctan 4/3, so x = −13/16 and −sin(arctan x) = 13/√425.

``check`` adds the angles as decimals."""
from math import atan, pi, sin, sqrt

PARAMS = {'a': 0.25, 'b': 0.5}
ANSWER = 0.6305926250944658
VARIANTS = [{'a': 0.5}, {'b': 1 / 3}]


def solve(a=0.25, b=0.5):
    d = 2 * b / (1 - b * b)
    x = (a - d) / (1 + a * d)
    return -x / sqrt(1 + x * x)


def check(a=0.25, b=0.5):
    return sin(pi + atan(a) - 2 * atan(b))
