"""ข้อ 31 — 9 + 3/(1 + 6/(4 + 5/(3 + 9/2))) = 165/16 = 10 5/16, so a, b, c = 10, 5, 16 and their ค.ร.น. is 80.

The answer is the ค.ร.น. ``terms`` lists the continued fraction (whole parts and numerators). ``check`` uses floats and searches c."""

from fractions import Fraction

PARAMS = {'w': (9, 1, 4, 3), 'num': (3, 6, 5), 'last': (9, 2)}
ANSWER = 80
VARIANTS = [{'w': (8, 1, 4, 3)}, {'last': (7, 2)}, {'num': (3, 6, 7)}]


def solve(w=(9, 1, 4, 3), num=(3, 6, 5), last=(9, 2)):
    import math
    x = Fraction(*last)
    for wi, ni in zip(reversed(w[1:]), reversed(num)):
        x = ni / (wi + x)
    x += w[0]
    a = x.numerator // x.denominator
    frac = x - a
    return math.lcm(a, frac.numerator, frac.denominator)


def check(w=(9, 1, 4, 3), num=(3, 6, 5), last=(9, 2)):
    import math
    x = last[0] / last[1]
    for wi, ni in zip(reversed(w[1:]), reversed(num)):
        x = ni / (wi + x)
    x += w[0]
    a = int(x)
    for c in range(1, 10 ** 5):
        b = round((x - a) * c)
        if abs((x - a) * c - b) < 1e-9 and math.gcd(b, c) == 1 and b > 0:
            return math.lcm(a, b, c)
    return None
