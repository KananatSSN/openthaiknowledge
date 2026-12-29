"""ข้อ 53 — bc = 1800 and 2700 = (b + c)² − 3bc, so b + c = 90 and the perimeter is 90 + 30√3.

``check`` finds b and c and tests the area with Heron's formula; k√3 is the area."""
from math import sqrt

PARAMS = {'k': 450}
ANSWER = 90 + 30 * 3 ** 0.5
VARIANTS = [{'k': 300}]


def solve(k=450):
    return sqrt(2700 + 3 * 4 * k) + 30 * sqrt(3)


def check(k=450):
    a, lo, hi = 30 * sqrt(3), 1.0, sqrt(4 * k)
    # b ≤ c = 4k/b; b² + c² − bc falls as b grows to √(4k)
    for _ in range(200):
        b = (lo + hi) / 2
        c = 4 * k / b
        lo, hi = (b, hi) if b * b + c * c - b * c > a * a else (lo, b)
    b, c = lo, 4 * k / lo
    s = (a + b + c) / 2
    assert abs(sqrt(s * (s - a) * (s - b) * (s - c)) - k * sqrt(3)) < 1e-6
    return 2 * s
