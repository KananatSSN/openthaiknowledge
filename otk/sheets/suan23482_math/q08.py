"""ข้อ 8 — the rule top = left × (right − 1) ÷ 2 fits the first two circles; the third gives b = 7, the fourth a = 16, and the fifth
x = 16 × 34 ÷ 2 = 272.

The answer is x. The rule is inferred from the examples. ``check`` searches a and b."""

from fractions import Fraction

PARAMS = {'ex': ((6, 15, 42), (8, 11, 40)), 'c3': (2, 3, 20), 'c4': (4, 9), 'c5k': 5}
ANSWER = 272
VARIANTS = [{'c5k': 4}, {'c4': (6, 9)}, {'c3': (2, 3, 26)}]
NOTE = 'The rule is inferred from the example circles.'


def solve(ex=((6, 15, 42), (8, 11, 40)), c3=(2, 3, 20), c4=(4, 9), c5k=5):
    f = lambda l_, r: Fraction(l_ * (r - 1), 2)
    assert all(f(l_, r) == t for l_, r, t in ex)
    b = (Fraction(2 * c3[2], c3[0]) + 1) / c3[1]
    a = f(*c4)
    v = f(a, c5k * b)
    return int(v) if v.denominator == 1 else float(v)


def check(ex=((6, 15, 42), (8, 11, 40)), c3=(2, 3, 20), c4=(4, 9), c5k=5):
    rule = lambda l_, r: l_ * (r - 1) / 2
    b = next(k for k in range(1, 1000) if rule(c3[0], c3[1] * k) == c3[2])
    a = rule(*c4)
    v = rule(a, c5k * b)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
