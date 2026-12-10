"""ข้อ 28 — the faces differ by 1 in 2 · 5 = 10 of the 36 outcomes: 10/36 = 5/18.

The answer is P(|a − b| = gap) for two s-sided dice. ``check`` lists every outcome."""

from fractions import Fraction

PARAMS = {'s': 6, 'gap': 1}
ANSWER = Fraction(5, 18)
VARIANTS = [{'gap': 2}, {'s': 8}, {'gap': 0}]


def solve(s=6, gap=1):
    return Fraction(s if gap == 0 else 2 * (s - gap), s * s)


def check(s=6, gap=1):
    return Fraction(sum(1 for a in range(1, s + 1) for b in range(1, s + 1) if abs(a - b) == gap), s * s)
