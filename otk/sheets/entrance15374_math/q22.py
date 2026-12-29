"""ข้อ 22 — with u = 3²ˣ, v = 2²ˣ: 2u² − uv − 3v² = (2u − 3v)(u + v) = 0, so (9/4)ˣ = 3/2, x = 1/2 and log₂ 8 = 3.

``check`` halves an interval of x on the equation as printed."""
from math import log, log2, sqrt

PARAMS = {'a': 2, 'b': 3, 'add': 7}
ANSWER = 3
VARIANTS = [{'add': 15}, {'a': 4, 'b': 5}]


def solve(a=2, b=3, add=7):
    m = b - a                           # au² − muv − bv² = (au − bv)(u + v)
    ratio = (m + sqrt(m * m + 4 * a * b)) / (2 * a)
    return log2(2 * log(ratio) / log(9 / 4) + add)


def check(a=2, b=3, add=7):
    def f(x):
        return a * 3 ** (4 * x) - (b - a) * 3 ** (2 * x) * 2 ** (2 * x) - b * 2 ** (4 * x)
    lo, hi = -3.0, 3.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return log2(2 * lo + add)
