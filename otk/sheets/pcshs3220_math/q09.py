"""ข้อ 9 — the second day's 375 is 125% of the first: 300 on day one, 675 in all.

The answer is the total tickets. ``check`` tries day-one sales."""

from fractions import Fraction

PARAMS = {'day2': 375, 'up': 25}
ANSWER = 675
VARIANTS = [{'up': 50}, {'day2': 450}, {'day2': 330, 'up': 10}]


def solve(day2=375, up=25):
    v = Fraction(day2 * 100, 100 + up) + day2
    return int(v) if v.denominator == 1 else float(v)


def check(day2=375, up=25):
    d1 = next(d for d in range(1, 10 ** 6) if d * (100 + up) == day2 * 100)
    return d1 + day2
