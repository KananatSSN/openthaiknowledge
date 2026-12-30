"""ข้อ 3 — A = 1/3 + 1/4 + 1/5 + 1/6 = 19/20 and B = 16 ÷ 8 = 2: only B is a whole number.

``check`` adds all fractions; last is the 6 of the last term of A."""
from fractions import Fraction

PARAMS = {'last': 6}
ANSWER = (Fraction(19, 20), 2)
VARIANTS = [{'last': 4}]


def solve(last=6):
    # 1 + 3 + … + (2n − 1) = n²
    return (sum((Fraction(1, n) for n in range(3, last + 1)), Fraction(0)), Fraction(1024, 64) / 8)


def check(last=6):
    a = Fraction(0)
    for n in range(3, last + 1):
        a += Fraction(n, sum(range(1, 2 * n, 2)))

    def group(d):
        return Fraction(1, d) + Fraction(1, 2 * d) + Fraction(1, 4 * d)
    return (a, group(64) / group(1024) / (group(1) / group(8)))

