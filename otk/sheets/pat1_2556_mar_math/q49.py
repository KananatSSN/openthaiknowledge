"""ข้อ 49 — with x = 1 in (1): 1 ∗ y = (1 ∗ 1)y = y. Then (2) gives x ∗ x = x, and (1) gives x ∗ (xy) = xy, so x ∗ z = z for every z.
The value is 6.

``chain`` = (2, 5, 5, 6) is read from the right. ``check`` takes x ∗ z = z·c(x) (the form (1) forces) and finds c from (2)
and (3)."""
from fractions import Fraction

PARAMS = {'chain': (2, 5, 5, 6)}
ANSWER = 6
VARIANTS = [{'chain': (3, 4, 9)}, {'chain': (6, 5, 5, 2)}, {'chain': (7, 1, Fraction(1, 2))}]


def solve(chain):
    return chain[-1]


def check(chain):
    # (1) with y = z/x: x ∗ z = (x ∗ x)z/x = z·c(x), c(x) = (x ∗ x)/x
    c = {Fraction(1): Fraction(1)}                       # (3)

    def factor(x):
        x = Fraction(x)
        if x not in c:
            once = c[Fraction(1)] * x                    # 1 ∗ x
            c[x] = once / once                           # (2): (1 ∗ x)·c(x) = 1 ∗ x
        return c[x]
    value = Fraction(chain[-1])
    for x in reversed(chain[:-1]):
        value *= factor(x)
    return value
