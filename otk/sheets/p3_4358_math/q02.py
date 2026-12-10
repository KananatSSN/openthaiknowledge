"""ข้อ 2 — 500 + 4 × 100 + 3 × 50 + 10 + 2 × 5 = 1,070 baht (option 3).

The money is a list of (face value in baht, count). The answer is the total in baht. ``check`` counts satang note by note."""

from fractions import Fraction

PARAMS = {'money': [(500, 1), (100, 4), (50, 3), (10, 1), (5, 2)]}
ANSWER = 1070
VARIANTS = [{'money': [(500, 1), (100, 3), (50, 3), (10, 1), (5, 2)]}, {'money': [(1000, 2), (20, 1), (1, 4)]}, {'money': [(50, 7), (10, 6), (0.5, 2)]}]


def solve(money=[(500, 1), (100, 4), (50, 3), (10, 1), (5, 2)]):
    def total(m):
        return sum(Fraction(str(v)) * k for v, k in m)
    v = total(money)
    return int(v) if v.denominator == 1 else float(v)


def check(money=[(500, 1), (100, 4), (50, 3), (10, 1), (5, 2)]):
    def satang(m):
        t = 0
        for v, k in m:
            for _ in range(k):
                t += round(v * 100)
        return t
    t = satang(money)
    return t // 100 if t % 100 == 0 else t / 100
