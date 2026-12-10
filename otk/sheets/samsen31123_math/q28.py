"""ข้อ 28 — r right and 50 − r wrong: 3r − 2(50 − r) = 35 gives r = 27, so 23 wrong.

The answer is the wrong answers. ``check`` tries every split."""

from fractions import Fraction

PARAMS = {'n': 50, 'plus': 3, 'minus': 2, 'score': 35}
ANSWER = 23
VARIANTS = [{'score': 60}, {'minus': 1, 'score': 80}, {'n': 40, 'score': 20}]


def solve(n=50, plus=3, minus=2, score=35):
    r = Fraction(score + minus * n, plus + minus)
    v = n - r
    return int(v) if v.denominator == 1 else None


def check(n=50, plus=3, minus=2, score=35):
    return next((n - r for r in range(n + 1) if plus * r - minus * (n - r) == score), None)
