"""ข้อ 17 — sides a − d, a, a + d with (a − d)² + a² = (a + d)² give a = 4d: a 3 : 4 : 5 triangle, and cos A + cos B = (3 + 4)/5 = 7/5.

The answer is cos A + cos B for common difference d. ``check`` searches the middle side and takes both
cosines from the law of cosines."""

from fractions import Fraction

PARAMS = {'d': 1}
ANSWER = Fraction(7, 5)
VARIANTS = [{'d': 2}, {'d': 7}, {'d': Fraction(1, 3)}]


def solve(d=1):
    a = 4 * d                                         # from (a − d)² + a² = (a + d)²
    return Fraction((a - d) + a) / (a + d)


def check(d=1):
    hits = [Fraction(k, 6) * d for k in range(7, 600) if (Fraction(k, 6) * d - d) ** 2 + (Fraction(k, 6) * d) ** 2
            == (Fraction(k, 6) * d + d) ** 2]
    assert len(hits) == 1
    x, y, c = hits[0] - d, hits[0], hits[0] + d       # legs x, y; hypotenuse c
    cos = lambda opp, s1, s2: (s1 * s1 + s2 * s2 - opp * opp) / (2 * s1 * s2)
    return cos(x, y, c) + cos(y, x, c)
