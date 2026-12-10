"""ข้อ 6 — boys are 7/15 and girls 8/15; absences are 1/14 of boys (N/30) and 1/8 of girls (N/15), a tenth in all: 54 present means
60 pupils and 6 absent, a gap of 48.

The answer is present − absent. ``check`` tries school sizes."""

from fractions import Fraction

PARAMS = {'boys': (7, 15), 'ab': (1, 14), 'ag': (1, 8), 'present': 54}
ANSWER = 48
VARIANTS = [{'present': 108}, {'ag': (1, 4), 'present': 50}, {'ab': (1, 7), 'present': 52}]
NOTE = 'Variants keep every count whole.'


def solve(boys=(7, 15), ab=(1, 14), ag=(1, 8), present=54):
    b = Fraction(*boys)
    absent_frac = b * Fraction(*ab) + (1 - b) * Fraction(*ag)
    n = present / (1 - absent_frac)
    v = present - n * absent_frac
    return int(v) if v.denominator == 1 else float(v)


def check(boys=(7, 15), ab=(1, 14), ag=(1, 8), present=54):
    for n in range(1, 10 ** 5):
        b = Fraction(n * boys[0], boys[1])
        g = n - b
        a = b * ab[0] / ab[1] + g * ag[0] / ag[1]
        if n - a == present and all(x.denominator == 1 for x in (b, b * ab[0] / ab[1], g * ag[0] / ag[1])):
            return int(present - a)
    return None
