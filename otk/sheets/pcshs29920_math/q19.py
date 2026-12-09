"""ข้อ 2.9 — mango loses 15 and gains 6, a net 9 pupils, and falls from 35% to 32%: 3% is 9 pupils, so 300.

The answer is the number of pupils. ``check`` tries class sizes against all four flavours."""

from fractions import Fraction

PARAMS = {'day1': (10, 35, 30, 25), 'day2': (10, 32, 28, 30), 'm2c': 15, 'k2m': 6}
ANSWER = 300
VARIANTS = [{'m2c': 12, 'k2m': 3, 'day2': (10, 32, 29, 29)}, {'day2': (10, 33, 27, 30), 'm2c': 15, 'k2m': 9}, {'day2': (10, 32, 26, 32), 'm2c': 21, 'k2m': 12}]
NOTE = 'Variants keep the two mango changes consistent; the other flavours are only checked through mango and kathi.'


def solve(day1=(10, 35, 30, 25), day2=(10, 32, 28, 30), m2c=15, k2m=6):
    v = Fraction((m2c - k2m) * 100, day1[1] - day2[1])
    return int(v) if v.denominator == 1 else float(v)


def check(day1=(10, 35, 30, 25), day2=(10, 32, 28, 30), m2c=15, k2m=6):
    for n in range(1, 10 ** 5):
        d1 = [Fraction(p * n, 100) for p in day1]
        d2 = [d1[0], d1[1] - m2c + k2m, d1[2] - k2m, d1[3] + m2c]
        if all(x.denominator == 1 for x in d1) and d2[1] == Fraction(day2[1] * n, 100) and d2[2] == Fraction(day2[2] * n, 100):
            return n
    return None
