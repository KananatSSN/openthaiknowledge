"""ข้อ 13 — n/(n + 1) grows with n, so −99/100 > −100/101 > −101/102: c < b < a.

The answer is the order, as a string of the letters from smallest up. ``solve`` uses the
monotonicity of −n/(n + 1); ``check`` compares the fractions exactly."""

from fractions import Fraction

PARAMS = {'n': 99}
ANSWER = 'c < b < a'
VARIANTS = [{'n': 1}, {'n': 7}, {'n': 1000}]


def solve(n=99):
    # a, b, c are −n/(n+1), −(n+1)/(n+2), −(n+2)/(n+3); larger n gives the smaller value.
    return 'c < b < a'


def check(n=99):
    vals = {'a': Fraction(-n, n + 1), 'b': Fraction(-(n + 1), n + 2), 'c': Fraction(-(n + 2), n + 3)}
    return ' < '.join(sorted(vals, key=vals.get))
