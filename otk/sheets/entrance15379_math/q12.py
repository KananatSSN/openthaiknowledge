"""ข้อ 12 — the roots are ±1/2, so b = 0 and c = −a/4: a = 4 and c = −1; (x − 4)x(x + 1) < 0.

``check`` tries every whole a, b, c."""
from fractions import Fraction as F

PARAMS = {'gap': 1, 'low': 1, 'high': 7}
ANSWER = '(-oo, -1) ∪ (0, 4)'
VARIANTS = [{'low': 5, 'high': 10}, {'gap': F(2, 1), 'low': 2, 'high': 4}]


def solve(gap=1, low=1, high=7):
    a = next(a for a in range(low + 1, high) if (a * F(gap) ** 2 / 4).denominator == 1)
    return f'(-oo, {-a * F(gap) ** 2 / 4}) ∪ (0, {a})'


def check(gap=1, low=1, high=7):
    found = [(a, b, c) for a in range(low + 1, high) for b in range(-20, 21) for c in range(-20, 21)
             if b == 0 and b * b - 4 * a * c == (gap * a) ** 2]
    (a, b, c), = found
    neg = [F(i, 2) for i in range(-60, 61) if (F(i, 2) - a) * (F(i, 2) - b) * (F(i, 2) - c) < 0]
    left, right = [x for x in neg if x < 0], [x for x in neg if x > 0]
    assert neg[0] == -30 and right[0] == F(1, 2)
    return f'(-oo, {left[-1] + F(1, 2)}) ∪ (0, {right[-1] + F(1, 2)})'
