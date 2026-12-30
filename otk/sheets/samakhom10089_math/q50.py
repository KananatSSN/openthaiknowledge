"""ข้อ 50 — b_n = log₂ a_n satisfies b_n² = b_{n+1}b_{n−1} with b₁ = 3, b₂ = 4: b₂₅₄₄ = 3(4/3)²⁵⁴³.

``check`` runs the recurrence with exact fractions; the answer is written as first(ratio)^power."""
from fractions import Fraction

PARAMS = {'first': 3, 'second': 4, 'N': 2544}
ANSWER = '3(4/3)^2543'
VARIANTS = [{'first': 2, 'second': 5, 'N': 100}]


def solve(first=3, second=4, N=2544):
    return f'{first}({Fraction(second, first)})^{N - 1}'


def check(first=3, second=4, N=2544):
    before, now = Fraction(first), Fraction(second)
    for _ in range(N - 2):
        before, now = now, now * now / before
    ratio = Fraction(second, first)
    power = next(k for k in (N - 2, N - 1, N) if first * ratio ** k == now)
    return f'{first}({ratio})^{power}'
