"""ข้อ 2 — after three days N/4 − 2 → N/12 − 8/3 → N/24 − 10/3 oranges remain, and N/24 − 10/3 = N/34 gives N = 272.

The answer is N for the final share 1/k. ``check`` replays the days for each N."""

from fractions import Fraction

PARAMS = {'k': 34, 'extra': 2}
ANSWER = 272
VARIANTS = [{'k': 30}, {'k': 40}, {'k': 28, 'extra': 1}]
NOTE = 'Variants change the final share; only those with a whole-number N are used.'


def solve(k=34, extra=2):
    take = (Fraction(3, 4), Fraction(2, 3), Fraction(1, 2))
    # left = c1 N + c0 after each day
    c1, c0 = Fraction(1), Fraction(0)
    for t in take:
        c1, c0 = c1 * (1 - t), c0 * (1 - t) - extra
    v = -c0 / (c1 - Fraction(1, k))
    return int(v) if v.denominator == 1 else float(v)


def check(k=34, extra=2):
    for N in range(1, 10 ** 6):
        left = Fraction(N)
        for t in (Fraction(3, 4), Fraction(2, 3), Fraction(1, 2)):
            left = left - t * left - extra
        if left == Fraction(N, k):
            return N
    return None
