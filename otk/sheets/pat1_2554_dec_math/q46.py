"""ข้อ 46 — −3 cos x = 2 sin² x with sin x > 0: 2c² − 3c − 2 = 0, cos x = −½, x = 120°. sec 360° − cos 240° = 1.5.

3 is ``k``. ``check`` finds x by bisection between 90° and 180°."""
import math

PARAMS = {'k': 3}
ANSWER = 1.5
TOL = 1e-6
VARIANTS = [{'k': 1}, {'k': 2}, {'k': 6}]


def solve(k):
    c = (k - math.sqrt(k * k + 16)) / 4
    return 1 / (4 * c ** 3 - 3 * c) - (2 * c * c - 1)


def check(k):
    g = lambda x: math.log2(-k * math.cos(x)) - 1 - 2 * math.log2(math.sin(x))
    lo, hi = math.pi / 2 + 1e-9, math.pi - 1e-9
    assert g(lo) < 0 < g(hi)
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if g(x) < 0 else (lo, x)
    return 1 / math.cos(3 * lo) - math.cos(2 * lo)
