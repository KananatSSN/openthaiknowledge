"""ข้อ 1.8 — 1/(√k + √(k + 1)) = √(k + 1) − √k, so the sum telescopes to √36 − 0 = 6.

The answer is the sum. ``n`` is the last radicand. ``check`` adds the terms."""

PARAMS = {'n': 36}
ANSWER = 6.0
VARIANTS = [{'n': 49}, {'n': 100}, {'n': 25}]
TOL = 1e-9


def solve(n=36):
    return n ** 0.5


def check(n=36):
    import math
    return sum(1 / (math.sqrt(k) + math.sqrt(k + 1)) for k in range(0, n))
