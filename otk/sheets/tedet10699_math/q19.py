"""ข้อ 19 — x = 32, and 1.5ʸ > 2.5 from y = 3.

``check`` folds the sheets; f is the 6 folds."""
from fractions import Fraction

PARAMS = {'f': 6}
ANSWER = 35
VARIANTS = [{'f': 4}]


def solve(f=6):
    y = next(k for k in range(1, 100) if Fraction(1, 5) * 3 ** k > Fraction(1, 2) * 2 ** k)
    return Fraction(1, 2) * 2 ** f + y


def check(f=6):
    a, b, y = 5, 2, None                         # tenths of a millimetre
    for k in range(1, 50):
        a, b = a + a, b + b + b
        if k == f:
            x = Fraction(a, 10)
        if b <= a:
            y = None
        elif y is None:
            y = k
    return x + y

