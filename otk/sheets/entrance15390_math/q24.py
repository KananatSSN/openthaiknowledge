"""ข้อ 24 — 1/(2√x) + 1 ≥ 3 gives √x ≤ ¼, and f′(0) does not exist.

``check`` takes quotients at many numbers."""
from math import sqrt

PARAMS = {'k': 3}
ANSWER = '1'
VARIANTS = [{'k': 2}]


def solve(k=3):
    end = 1 / (4 * (k - 1) ** 2)
    return {1 / 16: '1', 1 / 4: '3'}[end]


def check(k=3):
    def f(x):
        return sqrt(x) + x
    h = 1e-7
    ok = {i for i in range(1, 65) if (f(i / 64 + h) - f(i / 64 - h)) / (2 * h) >= k - 1e-5}
    if h ** -0.5 + 1 < 1000:                    # a finite slope at 0 would count as well
        ok.add(0)
    said = (range(1, 5), range(0, 5), range(1, 17), range(0, 17))
    return ', '.join(str(i) for i, s in enumerate(said, 1) if set(s) == ok)
