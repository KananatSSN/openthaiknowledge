"""ข้อ 43 — a₂₀ − a₁₀ = 10d = 30 gives d = 3 (and a₁ = −1); bₙ grows by 1 each step, so aₙ/bₙ → 3.

``gap`` = a₂₀ − a₁₀, ``four`` = the sum of the first four terms, ``step`` = bₙ₊₁ − bₙ. ``check`` takes the ratio at
n = 10⁹ from the sequences themselves."""
from fractions import Fraction

PARAMS = {'gap': 30, 'four': 14, 'step': 1}
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'gap': 50}, {'step': 4}, {'gap': -20, 'four': 5, 'step': 3}]


def solve(gap, four, step):
    return Fraction(gap, 10 * step)


def check(gap, four, step):
    d = Fraction(gap, 10)
    a1 = (Fraction(four) - 6 * d) / 4
    a = lambda n: a1 + (n - 1) * d
    assert sum(a(i) for i in range(1, 5)) == four and a(20) == a(10) + gap
    n = 10 ** 9
    return a(n) / (a(3) + (n - 1) * step)
