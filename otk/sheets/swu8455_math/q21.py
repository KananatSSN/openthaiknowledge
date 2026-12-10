"""ข้อ 21 — (99 − 90) : (90 − 84) = 9 : 6 = 3 : 2 (option 1).

The answer is the ratio. ``check`` tries small ratios."""

from fractions import Fraction

PARAMS = {'p1': 84, 'p2': 99, 'mix': 90}
ANSWER = (3, 2)
VARIANTS = [{'mix': 93}, {'p1': 80}, {'p2': 102, 'mix': 92}]


def solve(p1=84, p2=99, mix=90):
    import math
    a, b = p2 - mix, mix - p1
    g = math.gcd(a, b)
    return (a // g, b // g)


def check(p1=84, p2=99, mix=90):
    import math
    for s in range(2, 200):
        for a in range(1, s):
            b = s - a
            if math.gcd(a, b) == 1 and Fraction(a * p1 + b * p2, a + b) == mix:
                return (a, b)
    return None
