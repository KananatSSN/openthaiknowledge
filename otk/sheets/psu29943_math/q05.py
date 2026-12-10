"""ข้อ 5 — with u = 1/x and v = 1/y the system is 2u + 3v = 3 and −u + 4v = 1: v = 5/11, u = 9/11, so x = 11/9, y = 11/5 and
a + b + c + d = 36.

The answer is a + b + c + d. ``e1`` = (k, m, rhs) for (x + k)/x + (y + m)/y = rhs; ``e2`` = (k, m, rhs) for (x − k)/x − (y − m)/y = rhs.
``solve`` solves for u, v exactly; ``check`` searches x and y over fractions."""

from fractions import Fraction

PARAMS = {'e1': (2, 3, 5), 'e2': (1, 4, 1)}
ANSWER = 36
VARIANTS = [{'e1': (2, 3, 6)}, {'e2': (1, 5, 1)}, {'e1': (1, 2, 4), 'e2': (2, 1, 0)}]


def solve(e1=(2, 3, 5), e2=(1, 4, 1)):
    # k1 u + m1 v = rhs1 − 2 ; −k2 u + m2 v = rhs2
    a11, a12, b1 = e1[0], e1[1], e1[2] - 2
    a21, a22, b2 = -e2[0], e2[1], e2[2]
    det = a11 * a22 - a12 * a21
    u = Fraction(b1 * a22 - a12 * b2, det)
    v = Fraction(a11 * b2 - b1 * a21, det)
    x, y = 1 / u, 1 / v
    return abs(x.numerator) * 0 + x.numerator + x.denominator + y.numerator + y.denominator


def check(e1=(2, 3, 5), e2=(1, 4, 1)):
    hits = set()
    for q in range(1, 40):
        for p in range(-200, 201):
            if p == 0:
                continue
            x = Fraction(p, q)
            if (x + e1[0]) / x * 0 == 0:
                # y from the first equation, then test the second
                rest = e1[2] - (x + e1[0]) / x
                if rest == 1:
                    continue
                y = Fraction(e1[1]) / (rest - 1)
                if (x - e2[0]) / x - (y - e2[1]) / y == e2[2]:
                    hits.add(x.numerator + x.denominator + y.numerator + y.denominator)
    return hits.pop() if len(hits) == 1 else None
