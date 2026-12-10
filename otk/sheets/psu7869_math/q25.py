"""ข้อ 25 — Dan 1/3, Dream 1/6 of the other 2/3 (1/9), Dear half of Dream's (1/18): Dan + Dear = 7/18 of the money = 2100, so the money
is 5400 and Dream gets 600.

The answer is Dream's share. ``check`` tries totals."""

from fractions import Fraction

PARAMS = {'pair': 2100}
ANSWER = 600
VARIANTS = [{'pair': 700}, {'pair': 4200}, {'pair': 1400}]


def solve(pair=2100):
    M = Fraction(pair) / (Fraction(1, 3) + Fraction(1, 18))
    v = M / 9
    return int(v) if v.denominator == 1 else float(v)


def check(pair=2100):
    for M in range(18, 10 ** 6, 18):
        dan, dream = M // 3, (M - M // 3) // 6
        if dan + dream // 2 == pair:
            return dream
    return None
