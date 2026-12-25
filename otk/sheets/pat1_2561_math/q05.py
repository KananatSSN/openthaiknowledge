"""ข้อ 5 — the domain of √(3 − x) + √(2 + x) is [−2, 3] and |y| = |x| + 1 has range |y| ≥ 1, so A − B = (−1, 1).

r₁ is √(hi − x) + √(lo + x), r₂ is |y| = |x| + k. The answer is the ends of A − B. ``check`` filters a grid of
hundredths by membership in each set."""
from fractions import Fraction

PARAMS = {'lo': 2, 'hi': 3, 'k': 1}
ANSWER = (-1, 1)
VARIANTS = [{'k': 2, 'lo': 5}, {'lo': 1, 'k': 2}, {'hi': 1, 'k': 4, 'lo': 2}]


def solve(lo, hi, k):
    return -min(lo, k), min(hi, k)


def check(lo, hi, k):
    step = Fraction(1, 100)
    ys = [i * step for i in range(-1000, 1001)]
    in_a = lambda x: hi - x >= 0 and lo + x >= 0
    in_b = lambda y: abs(y) - k >= 0                    # some x has |x| = |y| − k
    left = [y for y in ys if in_a(y) and not in_b(y)]
    first, last = left[0], left[-1]
    return (first if not in_a(first - step) else first - step), (last if not in_a(last + step) else last + step)
