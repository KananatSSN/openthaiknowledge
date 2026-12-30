"""ข้อ 16 — The sides are as 1/6 : 1/7.5 : 1/10 = 5 : 4 : 3, a right triangle with the legs 7.5 and 10 and the perimeter 30.

``check`` finds the scale with Heron's formula; the options are written as their lower limits."""
from math import sqrt

PARAMS = {'h': (6, 7.5, 10)}
ANSWER = 29.5
VARIANTS = [{'h': (6, 6, 6)}]


def solve(h=(6, 7.5, 10)):
    # 1/S² = (Σ1/h)(…)(…)(…)
    a, b, c = (1 / v for v in h)
    area = 1 / sqrt((a + b + c) * (a + b - c) * (b + c - a) * (c + a - b))
    p = 2 * area * (a + b + c)
    low = [v for v in (23.5, 25.5, 27.5, 29.5, 31.5) if v <= p < v + 2]
    return low[0] if low else 'ไม่มี'


def check(h=(6, 7.5, 10)):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        x = (lo + hi) / 2                                   # x is the longest side
        y, z = x * h[0] / h[1], x * h[0] / h[2]
        foot = (x * x + y * y - z * z) / (2 * x)
        lo, hi = (x, hi) if sqrt(y * y - foot * foot) < h[0] else (lo, x)
    p = lo * (1 + h[0] / h[1] + h[0] / h[2])
    low = [v for v in (23.5, 25.5, 27.5, 29.5, 31.5) if v <= p < v + 2]
    return low[0] if low else 'ไม่มี'
