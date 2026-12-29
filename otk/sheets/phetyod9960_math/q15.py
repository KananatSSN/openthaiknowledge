"""ข้อ 15 — With t = |x|: (t² − 25)/(√(30 − t) − 5) → 10 · (−10) = −100, so the root is 10.

``check`` evaluates close to x = −5."""
from math import sqrt

PARAMS = {'a': 5}
ANSWER = 10
VARIANTS = [{'a': 4}]
TOL = 1e-4


def solve(a=5):
    return sqrt(2 * a * 2 * a)


def check(a=5):
    values = [abs((x * x - a * a) / (sqrt(a * a + a - sqrt(x * x)) - a)) for x in (-a - 1e-5, -a + 1e-5)]
    return sqrt(sum(values) / 2)
