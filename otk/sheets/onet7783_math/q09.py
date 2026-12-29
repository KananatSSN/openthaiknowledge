"""ข้อ 9 — With b₂ = 4 and ratio r: a₂ = 4r, a₄ = 4 + 3(4r − 4) and b₅ = 4r³ = a₄ + 8 give r³ = 3r, r = √3: b₆ = 4r⁴ = 36.

r = 1 is no root here. ``check`` scans for the ratio."""
import math

PARAMS = {'a1': 4, 'less': 8}
ANSWER = 36
VARIANTS = [{'a1': 5, 'less': 10}, {'less': 80}, {'a1': 1, 'less': 20}]


def solve(a1=4, less=8):
    # a1·r³ = a1 + 3(a1·r − a1) + less: r³ − 3r + 2 = less/a1, one root above 1
    r = 2.0
    for _ in range(200):
        r -= (r ** 3 - 3 * r + 2 - less / a1) / (3 * r * r - 3) if abs(r - 1) > 1e-9 else -0.5
    return a1 * r ** 4


def check(a1=4, less=8):
    def gap(r):
        a4 = a1 + 3 * (a1 * r - a1)
        return a1 * r ** 3 - a4 - less
    assert all(gap(k / 1000) < 0 for k in range(1, 1001))          # no ratio up to 1
    lo, hi = 1.0, 10.0
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if gap(r) < 0 else (lo, r)
    return a1 * math.pow(lo, 4)
