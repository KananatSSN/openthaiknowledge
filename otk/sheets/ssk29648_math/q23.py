"""ข้อ 1.23 — 3r − 2(50 − r) = 105 gives 5r = 205: 41 right.

The answer is the right answers. ``check`` tries every split."""

from fractions import Fraction

PARAMS = {'n': 50, 'plus': 3, 'minus': 2, 'score': 105}
ANSWER = 41
VARIANTS = [{'score': 90}, {'minus': 1, 'score': 130}, {'n': 40, 'score': 70}]


def solve(n=50, plus=3, minus=2, score=105):
    v = Fraction(score + minus * n, plus + minus)
    return int(v) if v.denominator == 1 else None


def check(n=50, plus=3, minus=2, score=105):
    return next((r for r in range(n + 1) if plus * r - minus * (n - r) == score), None)
