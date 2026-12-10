"""ข้อ 2.8 — the 15-circles touch at x = ±15; the 24-circle's centre is 36 above theirs; a big circle of radius R centred on the axis has
(R − 15)² = 15² + (60 − R)², so R = 40.

The answer is R. ``check`` bisects R in coordinates."""

from fractions import Fraction

PARAMS = {'a': 24, 'b': 15}
ANSWER = 40
VARIANTS = [{'a': 9, 'b': 20}, {'a': 16, 'b': 10}, {'a': 12, 'b': 18}]
NOTE = "Variants keep the top circle's height whole."


def solve(a=24, b=15):
    import math
    hgt = math.sqrt((a + b) ** 2 - b * b)               # top centre above the small centres
    # (R − b)² = b² + (hgt + a − R)²
    R = Fraction(b * b + int(hgt + a) ** 2 - b * b, 2 * (int(hgt + a) - b))
    assert hgt == int(hgt)
    return int(R) if R.denominator == 1 else float(R)


def check(a=24, b=15):
    import math
    hgt = math.sqrt((a + b) ** 2 - b * b)
    lo, hi = a + 0.0, 1000.0
    for _ in range(200):
        R = (lo + hi) / 2
        c = hgt + a - R                                    # big centre height (small centres at 0)
        lo, hi = (R, hi) if math.hypot(b, c) > R - b else (lo, R)
    return int(round(lo)) if abs(lo - round(lo)) < 1e-6 else lo
