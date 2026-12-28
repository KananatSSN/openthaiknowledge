"""ข้อ 3 — Every integer is n/1, so it is rational; it need not be natural or negative.

The answer lists what holds for every integer in [−n, n]. ``check`` uses decimals that stop."""
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 'ค'
VARIANTS = [{'n': 2}, {'n': 9}, {'n': 20}]


def solve(n=5):
    numbers = [Fraction(k) for k in range(-n, n + 1)]
    rational = all(v == Fraction(v.numerator, v.denominator) for v in numbers)
    truth = {'ก': all(v > 0 for v in numbers), 'ข': not rational, 'ค': rational, 'ง': all(v < 0 for v in numbers)}
    return ', '.join(k for k, t in truth.items() if t)


def check(n=5):
    kinds = [{'natural' if k > 0 else 'negative' if k < 0 else 'zero', 'rational' if k % 1 == 0 else 'irrational'}
             for k in range(-n, n + 1)]
    common = set.intersection(*kinds)
    names = {'ก': 'natural', 'ข': 'irrational', 'ค': 'rational', 'ง': 'negative'}
    return ', '.join(k for k, name in names.items() if name in common)
