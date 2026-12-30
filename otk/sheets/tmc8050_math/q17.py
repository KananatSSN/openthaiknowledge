"""ข้อ 17 — 1/(aₙ + 1) = 1/aₙ − 1/aₙ₊₁, so S = 1 − 1/a₁₀₁ lies between 0 and 1.

``check`` adds the first ten terms exactly, after which nothing visible is added; first is a₁."""
from fractions import Fraction

PARAMS = {'first': 1}
ANSWER = '0 < S < 1'
VARIANTS = [{'first': 0.5}]


def solve(first=1):
    top = round(1 / first)                 # S is just below 1/a₁
    return f'{top - 1} < S < {top}'


def check(first=1):
    a, total, labels = Fraction(first), Fraction(0), set()
    for n in range(1, 11):
        total += 1 / (a + 1)
        a = a * a + a
        if n > 3:
            assert total.denominator != 1
            labels.add(f'{int(total)} < S < {int(total) + 1}')
    assert len(labels) == 1
    return labels.pop()
