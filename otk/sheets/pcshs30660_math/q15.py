"""ข้อ 1.15 — novels at 36° are 10%, so magazines are 100 − 25 − 38 − 10 − 9 = 18%: textbooks lead by 20 points.

The answer is the difference in percentage points. ``check`` converts every share to degrees."""

from fractions import Fraction

PARAMS = {'texts': 25, 'school': 38, 'novel_deg': 36, 'comics': 9}
ANSWER = 20
VARIANTS = [{'novel_deg': 54}, {'school': 40}, {'comics': 12, 'texts': 20}]


def solve(texts=25, school=38, novel_deg=36, comics=9):
    mag = 100 - texts - school - Fraction(novel_deg, 360) * 100 - comics
    v = school - mag
    return int(v) if v.denominator == 1 else float(v)


def check(texts=25, school=38, novel_deg=36, comics=9):
    deg = {"t": texts * Fraction(360, 100), "s": school * Fraction(360, 100), "n": Fraction(novel_deg), "c": comics * Fraction(360, 100)}
    mag_deg = 360 - sum(deg.values())
    v = (deg["s"] - mag_deg) * 100 / 360
    return int(v) if v.denominator == 1 else float(v)
