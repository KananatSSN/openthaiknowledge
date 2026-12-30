"""ข้อ 21 — The centre is (5, 4) with radius 5, and y = x meets the circle at (1, 1) and (8, 8): only (8, 8) is an option.

``check`` finds the radius by bisection and tests the options; L is the length of the chord."""
from math import sqrt

PARAMS = {'L': 6}
ANSWER = '(8, 8)'
VARIANTS = [{'L': 8}]


def solve(L=6):
    # t² − (r + 4)t + 8 = 0
    r = sqrt(16 + L * L / 4)
    roots = [(r + 4 + s * sqrt((r + 4) ** 2 - 32)) / 2 for s in (-1, 1)]
    names = {'(2, 2)': 2, '(√2, √2)': sqrt(2), '(2√2, 2√2)': sqrt(8), '(8, 8)': 8}
    return ', '.join(n for n, v in names.items() if min(abs(v - t) for t in roots) < 1e-9) or 'ไม่มี'


def check(L=6):
    lo, hi = 4.0, 100.0
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if 2 * sqrt(r * r - 16) < L else (lo, r)
    options = {'(2, 2)': 2, '(√2, √2)': sqrt(2), '(2√2, 2√2)': sqrt(8), '(8, 8)': 8}
    return ', '.join(n for n, v in options.items() if abs((v - lo) ** 2 + (v - 4) ** 2 - lo * lo) < 1e-6) or 'ไม่มี'
