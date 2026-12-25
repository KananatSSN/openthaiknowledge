"""ข้อ 39 — z = x + yi gives 4x + 2y = 6 and 2y = 2, so z = 1 + i and |(z − z̄)(z + z̄)| = |2i · 2| = 4.

``rhs`` is 6 + 2i as a pair. ``check`` eliminates z̄ using the conjugate of the equation."""
from fractions import Fraction

PARAMS = {'rhs': (6, 2)}
ANSWER = 4
VARIANTS = [{'rhs': (10, 6)}, {'rhs': (8, -4)}, {'rhs': (1, 3)}]


def solve(rhs):
    y = Fraction(rhs[1], 2)
    x = (rhs[0] - 2 * y) / 4
    return abs(4 * x * y)


def check(rhs):
    p, q, r = 1 + 1j, 3 - 1j, complex(*rhs)              # p z̄ + q z = r
    z = (q.conjugate() * r - p * r.conjugate()) / (abs(q) ** 2 - abs(p) ** 2)
    assert abs(p * z.conjugate() + q * z - r) < 1e-9
    return abs((z - z.conjugate()) * (z + z.conjugate()))
