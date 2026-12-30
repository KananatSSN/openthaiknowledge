"""ข้อ 6 — r² = 1540/(22/7 · 10) = 49, r = 7, and 2 · 22/7 · 7 · (7 + 10) = 748.

``check`` searches the radius; v is the volume."""
from math import sqrt

PARAMS = {'v': 1540}
ANSWER = 748
TOL = 1e-06
VARIANTS = [{'v': 6160}]


def solve(v=1540):
    r = sqrt(v * 7 / 220)
    return 2 * 22 / 7 * r * (r + 10)


def check(v=1540):
    r = next(k for k in range(1, 100) if 22 * k * k * 10 == 7 * v)
    return 2 * 22 * r * r / 7 + 2 * 22 * r * 10 / 7

