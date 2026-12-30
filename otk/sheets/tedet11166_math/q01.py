"""ข้อ 1 — 0.032. The answer is the option number.

``check`` compares in hundred-thousandths; o lists thousandths and the power of ten."""
from fractions import Fraction

PARAMS = {'o': [(3200, -2), (3020, -1), (32, 1), (302, 2), (32, 3)]}
ANSWER = 1
VARIANTS = [{'o': [(3020, -1), (32, 1), (302, 2), (32, 3), (3200, -2)]}]


def solve(o=[(3200, -2), (3020, -1), (32, 1), (302, 2), (32, 3)]):
    x = [Fraction(n, 1000) * Fraction(10) ** p for n, p in o]
    return x.index(min(x)) + 1


def check(o=[(3200, -2), (3020, -1), (32, 1), (302, 2), (32, 3)]):
    whole = [n * 10 ** (p + 2) for n, p in o]
    return sorted(zip(whole, range(1, 6)))[0][1]

