"""ข้อ 2.5 — the legs' horizontal parts add to 24 − 8 = 16 and satisfy 14² − q² = 10² − p², so p = 5: cos x = 5/10, x = 60° and 2x = 120.

The answer is 2x. ``check`` builds the trapezoid in coordinates."""

from fractions import Fraction

PARAMS = {'ab': 24, 'bc': 14, 'cd': 8, 'ad': 10}
ANSWER = 120
VARIANTS = [{'ad': 9, 'bc': 13}, {'cd': 12, 'bc': 13, 'ad': 11}, {'ab': 30, 'cd': 14, 'bc': 14, 'ad': 10}]
TOL = 1e-6
NOTE = 'Variants keep a consistent trapezoid.'


def solve(ab=24, bc=14, cd=8, ad=10):
    import math
    s = ab - cd
    p = Fraction(s * s + ad * ad - bc * bc, 2 * s)
    v = 2 * math.degrees(math.acos(p / ad))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v


def check(ab=24, bc=14, cd=8, ad=10):
    import math
    s = ab - cd
    g = lambda p: (s - p) ** 2 + (ad * ad - p * p) - bc * bc
    lo, hi = -ad + 1e-12, ad - 1e-12
    for _ in range(300):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (g(m) > 0) == (g(lo) > 0) else (lo, m)
    v = 2 * math.degrees(math.atan2(math.sqrt(ad * ad - lo * lo), lo))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
