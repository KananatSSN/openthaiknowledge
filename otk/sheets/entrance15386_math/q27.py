"""ข้อ 27 — P(A ∪ B) = 0.8, so 0.5 + 0.6 − 0.8.

``check`` tries tenths for the four regions."""
from fractions import Fraction as F

PARAMS = {'a': 5, 'b': 6, 'out': 2}             # in tenths
ANSWER = 0.3
VARIANTS = [{'out': 1}, {'a': 4}]


def solve(a=5, b=6, out=2):
    return F(a + b + out - 10, 10)


def check(a=5, b=6, out=2):
    return next(F(n, 10) for n in range(11) if min(a - n, b - n) >= 0 and (a - n) + (b - n) + n + out == 10)
