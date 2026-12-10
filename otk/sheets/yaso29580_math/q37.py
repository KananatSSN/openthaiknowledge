"""ข้อ 2.9 — △EFD ~ △ABC (E ↔ A, F ↔ B) with scale AB/EF = 20/14: y = 21·10/7 = 30 and 14 + x = (8 + x)·10/7 gives x = 6, so y − x = 24.

The answer is y − x for EF, FD, EC, AB and DA. ``check`` scans x."""

from fractions import Fraction

PARAMS = {'ef': 14, 'fd': 21, 'ec': 8, 'ab': 20, 'da': 14}
ANSWER = 24
VARIANTS = [{'ab': 21}, {'ec': 6, 'da': 12}, {'ef': 7, 'ab': 14, 'fd': 9}]
TOL = 1e-6


def solve(ef=14, fd=21, ec=8, ab=20, da=14):
    k = Fraction(ab, ef)
    y = fd * k
    x = (da - ec * k) / (k - 1)
    v = y - x
    return int(v) if v.denominator == 1 else float(v)


def check(ef=14, fd=21, ec=8, ab=20, da=14):
    k = ab / ef
    best = min((abs((da + x / 100) - (ec + x / 100) * k), x / 100) for x in range(-100000, 100001))
    x = best[1]
    v = fd * k - x
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
