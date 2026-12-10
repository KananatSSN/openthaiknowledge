"""ข้อ 19 — with base 2√3 and height h, r = area/s gives √3 + √(3 + h²) = √3h, i.e. 2h² = 6h: h = 3.

The answer is the height. ``check`` bisects h against the inradius."""

PARAMS = {'base2': 12, 'r': 1}
ANSWER = 3.0
VARIANTS = [{'base2': 27}, {'r': 0.5}, {'base2': 48, 'r': 2}]
TOL = 1e-6


def solve(base2=12, r=1):
    import math
    hb = math.sqrt(base2) / 2
    # r(hb + √(hb² + h²)) = hb·h  ->  h = 2 r hb² / (hb² − r²)
    return 2 * r * hb * hb / (hb * hb - r * r)


def check(base2=12, r=1):
    import math
    hb = math.sqrt(base2) / 2
    lo, hi = 2 * r + 1e-9, 1e6
    for _ in range(300):
        h = (lo + hi) / 2
        inr = hb * h / (hb + math.hypot(hb, h))
        lo, hi = (h, hi) if inr < r else (lo, h)
    return lo
