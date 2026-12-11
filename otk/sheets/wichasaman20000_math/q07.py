"""ข้อ 7 — each pair a₂ₖ₋₁ − a₂ₖ is −d, and there are 50 pairs: −50d = 40, d = −4/5.

The answer is d. ``check`` takes a₁ = 0 (it cancels), builds the sequence for a trial d and solves the
linear relation from two trials."""

from fractions import Fraction

PARAMS = {'n': 100, 'total': 40}
ANSWER = Fraction(-4, 5)
VARIANTS = [{'total': -30}, {'n': 20}, {'n': 6, 'total': 9}]


def solve(n=100, total=40):
    return Fraction(-total, n // 2)


def check(n=100, total=40):
    alt = lambda d: sum((-1) ** i * (5 + i * d) for i in range(n))
    s0, s1 = alt(Fraction(0)), alt(Fraction(1))          # linear in d
    return (total - s0) / (s1 - s0)
