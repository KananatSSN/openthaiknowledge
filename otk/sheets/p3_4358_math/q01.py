"""ข้อ 1 — 1,000 + 500 + 2 × 100 + 2 × 10 + 1 + 3 × 0.25 = 1,721.75 baht (option 2).

The money is a list of (face value in baht, count). The answer is the total in baht. ``check`` counts satang note by note."""

from fractions import Fraction

PARAMS = {'money': [(1000, 1), (500, 1), (100, 2), (10, 2), (1, 1), (0.25, 3)]}
ANSWER = 1721.75
VARIANTS = [{'money': [(1000, 1), (500, 1), (100, 2), (10, 2), (1, 1), (0.25, 1)]}, {'money': [(500, 2), (20, 3), (0.5, 3)]}, {'money': [(100, 7), (5, 3), (0.25, 4)]}]


def solve(money=[(1000, 1), (500, 1), (100, 2), (10, 2), (1, 1), (0.25, 3)]):
    def total(m):
        return sum(Fraction(str(v)) * k for v, k in m)
    v = total(money)
    return int(v) if v.denominator == 1 else float(v)


def check(money=[(1000, 1), (500, 1), (100, 2), (10, 2), (1, 1), (0.25, 3)]):
    def satang(m):
        t = 0
        for v, k in m:
            for _ in range(k):
                t += round(v * 100)
        return t
    t = satang(money)
    return t // 100 if t % 100 == 0 else t / 100
