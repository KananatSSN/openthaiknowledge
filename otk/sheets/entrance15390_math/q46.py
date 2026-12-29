"""ข้อ 46 — the foci are (6, −2) and (−4, −2): 2/5 + 28/5.

``check`` finds c from the difference of the distances of a point of the curve."""
from math import hypot

PARAMS = {'c': -8}                              # 3x + 4y + c = 0
ANSWER = 6
VARIANTS = [{'c': 30}, {'c': -30}]


def solve(c=-8):
    return (abs(18 - 8 + c) + abs(-12 - 8 + c)) / 5


def check(c=-8):
    x, y = 9.0, -2 + 3 * 3 ** 0.5               # (x − 1)²/16 − (y + 2)²/9 = 1
    assert abs(9 * x * x - 16 * y * y - 18 * x - 64 * y - 199) < 1e-9
    lo, hi = 4.0, 50.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if hypot(x - 1 + m, y + 2) - hypot(x - 1 - m, y + 2) < 8 else (lo, m)
    return sum(abs(3 * (1 + s * lo) + 4 * -2 + c) / 5 for s in (1, -1))
