"""ข้อ 21 — (√((x − 1)²) − 4)/(x − 5)² ≤ 0 means x ≠ 5 and |x − 1| ≤ 4: −3 ≤ x < 5, i.e. [−3, 5).

The answer is (lo, hi, lo closed, hi closed). ``solve`` reads the conditions; ``check`` scans exact values."""

from fractions import Fraction

PARAMS = {'shift': 1, 'r': 4, 'pole': 5}
ANSWER = (-3, 5, True, False)
VARIANTS = [{'pole': 7}, {'r': 2}, {'shift': 0, 'r': 3, 'pole': -3}]


def solve(shift=1, r=4, pole=5):
    lo, hi = shift - r, shift + r
    return (lo, hi, lo != pole, hi != pole)


def check(shift=1, r=4, pole=5):
    xs = [Fraction(k, 4) for k in range(-80, 81)]
    ok = [x for x in xs if x != pole and (abs(x - shift) - r) / (x - pole) ** 2 <= 0]
    lo, hi = min(ok), max(ok)
    lo_c = lo == shift - r
    hi_c = hi == shift + r
    return (int(lo) if lo_c else int(shift - r), int(hi) if hi_c else int(shift + r), lo_c, hi_c)
