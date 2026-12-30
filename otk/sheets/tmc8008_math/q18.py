"""ข้อ 18 — With the side s: MC = s/6 and IT = 2s/3 = 1, so s = 3/2, MC = 1/4 and TM = (s²/6)/1 = 3/8: together 5/8.

``check`` builds the areas; it is the length IT."""
from fractions import Fraction

PARAMS = {'it': 1}
ANSWER = 5 / 8
VARIANTS = [{'it': 2}]


def solve(it=1):
    s = Fraction(3, 2) * it
    return float(s / 6 + s * s / 6 / it)


def check(it=1):
    lo, hi = Fraction(it), Fraction(3 * it)
    # the right strips have the width (s − it)/2 and the area s²/6 each
    for _ in range(60):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if (s - it) / 2 * s < s * s / 6 else (lo, s)
    part = float(s * s / 6)
    low = float(s) - 2 * part / it
    assert abs(low * it / 2 - part) < 1e-9
    return round(part / it + float(s - it) / 2, 9)

