"""ข้อ 24 — the triangle has height 12 and area 108; the largest rectangle on the base takes half of it: 54 cm².

The answer is the largest area. ``check`` tries rectangle heights."""

from fractions import Fraction

PARAMS = {'leg': 15, 'base': 18}
ANSWER = 54
VARIANTS = [{'leg': 13, 'base': 10}, {'leg': 17, 'base': 16}, {'leg': 25, 'base': 14}]


def solve(leg=15, base=18):
    import math
    h = math.isqrt(leg * leg - (base // 2) ** 2)
    v = Fraction(base * h, 4)
    return int(v) if v.denominator == 1 else float(v)


def check(leg=15, base=18):
    import math
    H = math.sqrt(leg * leg - (base / 2) ** 2)
    best = max(base * (1 - y / H) * y for y in (H * i / 10000 for i in range(10001)))
    return int(round(best)) if abs(best - round(best)) < 1e-3 else best
