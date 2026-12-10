"""ข้อ 31 — in 6 years the brother is 8, so the sister will be 24 and is 18 now; the mother is 42. The sister turns 42 in 24 years:
พ.ศ. 2590.

The answer is the year. ``check`` steps through the years."""

from fractions import Fraction

PARAMS = {'year': 2566, 'bro': 2, 'later': 6, 'r1': (3, 7), 'r2': (1, 3)}
ANSWER = 2590
VARIANTS = [{'bro': 5}, {'later': 9}, {'r1': (2, 5)}]
NOTE = 'Variants keep the ages whole.'


def solve(year=2566, bro=2, later=6, r1=(3, 7), r2=(1, 3)):
    sis = (bro + later) / Fraction(*r2) - later
    mom = sis / Fraction(*r1)
    v = year + mom - sis
    return int(v) if v.denominator == 1 else float(v)


def check(year=2566, bro=2, later=6, r1=(3, 7), r2=(1, 3)):
    for sis in range(1, 200):
        if Fraction(bro + later) == Fraction(sis + later) * r2[0] / r2[1]:
            mom = Fraction(sis) * r1[1] / r1[0]
            y, age = year, sis
            while age < mom:
                y += 1
                age += 1
            return y
    return None
