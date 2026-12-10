"""ข้อ 23 — (5,000 − 1,600) ÷ 3 = 3,400 ÷ 3 = 1,133.33 baht each, to the satang as the key prints it.

The answer is (have − spent) ÷ k rounded half up to 2 decimal places. ``check`` does the long division in satang."""

from fractions import Fraction

PARAMS = {'have': 5000, 'spent': 1600, 'k': 3}
ANSWER = 1133.33
VARIANTS = [{'k': 6}, {'spent': 1250}, {'have': 1000, 'spent': 100, 'k': 7}]


def solve(have=5000, spent=1600, k=3):
    v = Fraction(have - spent, k)
    v = Fraction(int(v * 100 + Fraction(1, 2)), 100)
    return int(v) if v.denominator == 1 else float(v)


def check(have=5000, spent=1600, k=3):
    satang = (have - spent) * 100
    q, r = divmod(satang, k)
    if 2 * r >= k:
        q += 1
    return q // 100 if q % 100 == 0 else q / 100
