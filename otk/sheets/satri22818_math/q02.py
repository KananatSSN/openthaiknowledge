"""ข้อ 2 — the values are 221, 131, 61 and 73: a − c ÷ b + d × e is largest (option 1).

The answer is the option. ``check`` evaluates with floats."""

from fractions import Fraction

PARAMS = {'a': 100, 'b': 3, 'c': 12, 'd': 25, 'e': 5}
ANSWER = 1
VARIANTS = [{'a': 20}, {'d': 5, 'e': 2, 'a': 10}, {'c': 60, 'e': 20}]


def solve(a=100, b=3, c=12, d=25, e=5):
    a_, b_, c_, d_, e_ = (Fraction(x) for x in (a, b, c, d, e))
    v = [a_ - c_ / b_ + d_ * e_, a_ + b_ * c_ - d_ / e_, c_ * e_ + a_ / d_ - b_, a_ / e_ * b_ - c_ + d_]
    return v.index(max(v)) + 1


def check(a=100, b=3, c=12, d=25, e=5):
    v = [a - c / b + d * e, a + b * c - d / e, c * e + a / d - b, a / e * b - c + d]
    return v.index(max(v)) + 1
