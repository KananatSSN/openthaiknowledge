"""ข้อ 24 — det(3(A⁻¹)ᵗ) = 9/d, so 2d + 27/d − 55 = 0: 2d² − 55d + 27 = (2d − 1)(d − 27), and d = 27.

The answer is det A. ``check`` tries whole-number determinants with a matrix of that determinant."""
from fractions import Fraction
from math import isqrt

PARAMS = {'c': 55}
ANSWER = 27
VARIANTS = [{'c': 21}, {'c': 15}]


def solve(c=55):
    s = isqrt(c * c - 216)
    assert s * s == c * c - 216
    return max(Fraction(e, 4) for e in (c - s, c + s) if e % 4 == 0)


def check(c=55):
    found = []
    for d in range(-200, 201):
        if d:
            a, b, e, f = 1, 2, 3, d + 6     # det = d
            inv_t = [[Fraction(f, d), Fraction(-e, d)], [Fraction(-b, d), Fraction(a, d)]]
            t = [[3 * x for x in row] for row in inv_t]
            if 2 * d + 3 * (t[0][0] * t[1][1] - t[0][1] * t[1][0]) - c == 0:
                found.append(d)
    return max(found)
