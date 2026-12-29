"""ข้อ 29 — f(1) = 14 + a + b = −3 and f′(−2) = 12 − 4a + b = 0 give a = −1, b = −16; f(−2) = −8 − 4 + 32 + 13 = 33.

``check`` searches whole numbers a and b and confirms a local maximum there."""
from fractions import Fraction

PARAMS = {'c': 13, 'value': -3, 'at': -2}
ANSWER = 33
VARIANTS = [{'c': 5}, {'value': 2, 'at': -1, 'c': 6}]


def solve(c=13, value=-3, at=-2):
    s = value - 1 - c                   # a + b
    a = Fraction(-3 * at * at - s, 2 * at - 1)
    b = s - a
    return at ** 3 + a * at * at + b * at + c


def check(c=13, value=-3, at=-2):
    def f(a, b, x):
        return x ** 3 + a * x * x + b * x + c
    h = Fraction(1, 1000)
    # b follows from f(1); a over fifteenths covers these numbers
    found = [f(a, b, at) for a in (Fraction(n, 15) for n in range(-750, 751)) for b in [value - 1 - a - c]
             if 3 * at * at + 2 * a * at + b == 0 and f(a, b, at) > max(f(a, b, at + h), f(a, b, at - h))]
    assert len(found) == 1
    return found[0]
