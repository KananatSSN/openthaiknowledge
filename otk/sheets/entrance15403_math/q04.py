"""ข้อ 4 — An odd number has an odd square, and aⁿ = bⁿ for every whole n includes n = 1, so a = b: 1 and 3 are both right (the key has 1).
0.5² < 0.5, and 0 · √2 = 0 is rational.

``check`` tests numbers, writing p + q√2 for the irrational ones."""
from fractions import Fraction as F

PARAMS = {'powers': 'every'}                    # aⁿ = bⁿ for every whole n > 0, or for n = 2 only
ANSWER = '1, 3'
VARIANTS = [{'powers': 'two'}]


def solve(powers='every'):
    return '1, 3' if powers == 'every' else '1'


def check(powers='every'):
    G = [F(k, 2) for k in range(-8, 9)]
    one = all(a * a % 2 == 1 for a in range(-9, 10, 2))
    two = all(a * a >= a for a in G if a >= 0)
    N = range(1, 6) if powers == 'every' else (2,)
    three = all(a == b for a in G for b in G if all(a ** n == b ** n for n in N))
    four = all(a * q != 0 for a in G for q in G if q)       # a(p + q√2) is irrational when aq ≠ 0
    t = (one, two, three, four)
    return '5' if all(t) else ', '.join(str(i) for i, v in enumerate(t, 1) if v)
