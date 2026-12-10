"""ข้อ 10 — x/6 + x/12 + x/7 + 5 + x/2 + 4 = x gives (3/28)x = 9: 84.

The answer is the age. ``check`` tries ages."""

from fractions import Fraction

PARAMS = {'parts': ((1, 6), (1, 12), (1, 7), (1, 2)), 'years': (5, 4)}
ANSWER = 84
VARIANTS = [{'years': (5, 7)}, {'years': (2, 4)}, {'years': (10, 8)}]
NOTE = 'Variants change the 5 and 4 years so the age stays whole.'


def solve(parts=((1, 6), (1, 12), (1, 7), (1, 2)), years=(5, 4)):
    rest = 1 - sum(Fraction(*p) for p in parts)
    v = sum(years) / rest
    return int(v) if v.denominator == 1 else float(v)


def check(parts=((1, 6), (1, 12), (1, 7), (1, 2)), years=(5, 4)):
    for x in range(1, 10000):
        if abs(sum(x * a / b for a, b in parts) + sum(years) - x) < 1e-9:
            return x
    return None
