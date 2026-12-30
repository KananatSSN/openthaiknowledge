"""ข้อ 29 — The width is 4 + √24 + √72 + 6, so the perimeter is 44 + 4√6 + 12√2.

``check`` slides the circles until they touch and looks for the whole numbers; d is the diameter 8 of the middle circle."""
from math import sqrt

PARAMS = {'d': 8}
ANSWER = 68
VARIANTS = [{'d': 10}]


def solve(d=8):
    def split(v):                               # √v = p√q
        p = max(p for p in range(1, 20) if v % (p * p) == 0)
        return p, v // (p * p)
    r = d // 2
    p, q = split((r + 3) ** 2 - (12 - 3 - r) ** 2)
    u, w = split(9 ** 2 - 3 ** 2)
    return 2 * (r + 6 + 12) + 2 * p + q + 2 * u + w


def check(d=8):
    r = d / 2
    def slide(c, own, height, other):
        low, high = 0.0, 40.0
        for _ in range(100):
            mid = (low + high) / 2
            low, high = (mid, high) if abs(complex(mid, height - c.imag)) < own + other else (low, mid)
        return complex(c.real + low, height)
    small = slide(complex(r, r), r, 9, 3)
    big = slide(small, 3, 6, 6)
    around = 2 * (big.real + 6 + 12)
    out = set()
    for c, e in ((2, 3), (2, 5), (2, 6), (2, 7), (3, 5), (3, 6), (3, 7), (5, 6), (5, 7), (6, 7)):
        for b in range(1, 25):
            for f in range(1, 25):
                a = around - b * sqrt(c) - f * sqrt(e)
                if a > 0 and abs(a - round(a)) < 1e-10:
                    out.add(round(a) + b + c + f + e)
    return out.pop() if len(out) == 1 else None

