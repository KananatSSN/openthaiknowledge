"""ข้อ 7 — sin 2x = a² − 1 = 1 − b² = (a² − b²)/2 and cos 2x = −ab, so sin 4x = 2·(a² − b²)/2·(−ab) = ab³ − a³b: choice 3.

``n`` is the 4 of sin 4x. The answer lists the choices that agree. ``check`` uses several angles."""
import math

PARAMS = {'n': 4}
ANSWER = (3,)
VARIANTS = [{'n': -4}, {'n': 2}, {'n': 8}]


def solve(n):
    # sin(−4x) changes the sign; the other multiples match nothing
    return {4: (3,), -4: (4,)}.get(n, ())


def check(n):
    good = [True] * 4
    for x in (0.3, 1.1, 2.5, 4.0):
        a, b = math.sin(x) + math.cos(x), math.sin(x) - math.cos(x)
        values = ((a ** 3 * b - a * b ** 3) / 2, (a * b ** 3 - a ** 3 * b) / 2, a * b ** 3 - a ** 3 * b, a ** 3 * b - a * b ** 3)
        good = [g and abs(v - math.sin(n * x)) < 1e-9 for g, v in zip(good, values)]
    return tuple(i for i, g in enumerate(good, 1) if g)
