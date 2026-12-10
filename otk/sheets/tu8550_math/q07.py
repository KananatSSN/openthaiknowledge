"""ข้อ 7 — with t ten-baht coins there are t/5 fives, t/2 twos and t/10 ones, worth 12.1t = 3630: t = 300 and 540 coins.

The answer is the coins. ``check`` tries t."""

from fractions import Fraction

PARAMS = {'total': 3630, 'k': (5, 2, 10)}
ANSWER = 540
VARIANTS = [{'total': 2420}, {'k': (5, 5, 10), 'total': 3450}, {'total': 1210}]


def solve(total=3630, k=(5, 2, 10)):
    worth = 10 + Fraction(5, k[0]) + Fraction(2, k[1]) + Fraction(1, k[2])
    t = total / worth
    v = t * (1 + Fraction(1, k[0]) + Fraction(1, k[1]) + Fraction(1, k[2]))
    return int(v) if v.denominator == 1 else float(v)


def check(total=3630, k=(5, 2, 10)):
    for t in range(1, 10 ** 5):
        if all(t % x == 0 for x in k) and 10 * t + 5 * (t // k[0]) + 2 * (t // k[1]) + t // k[2] == total:
            return t + sum(t // x for x in k)
    return None
