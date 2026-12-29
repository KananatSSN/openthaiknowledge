"""ข้อ 61 — αβ = 1, so s³ = 18 + 3s and s = 3.

``check`` adds all nine pairs of cube roots and keeps the real sums."""
from cmath import exp, pi

PARAMS = {'n': 9}                               # n ± √(n² − 1); 4√5 = √80
ANSWER = 3
VARIANTS = [{'n': 26}, {'n': 55}]


def solve(n=9):
    return next(s for s in range(1, 100) if s ** 3 - 3 * s == 2 * n)


def check(n=9):
    r = (n * n - 1) ** 0.5
    big = (n + r) ** (1 / 3)
    small = 1 / big                             # (n + r)(n − r) = 1
    assert abs(small ** 3 - (n - r)) < 1e-9
    w = [exp(2j * pi * k / 3) for k in range(3)]
    s, = {round((big * u + small * v).real, 9) for u in w for v in w if abs((big * u + small * v).imag) < 1e-9}
    return s
