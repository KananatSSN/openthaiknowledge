"""ข้อ 13 — failing at least one has probability 0.8, so passing both is 0.2; passing at least one is 0.5 + 0.3 − 0.2 = 0.6.

The answer is the probability. Probabilities are in tenths. ``check`` uses a table of the four outcomes."""

from fractions import Fraction

PARAMS = {'p1': 5, 'p2': 3, 'notboth': 8}
ANSWER = 0.6
VARIANTS = [{'p1': 6}, {'notboth': 9}, {'p1': 4, 'p2': 4, 'notboth': 7}]
TOL = 1e-12


def solve(p1=5, p2=3, notboth=8):
    v = Fraction(p1 + p2 - (10 - notboth), 10)
    return float(v)


def check(p1=5, p2=3, notboth=8):
    both = 10 - notboth
    only1, only2 = p1 - both, p2 - both
    neither = 10 - both - only1 - only2
    return (10 - neither) / 10
