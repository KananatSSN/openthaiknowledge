"""ข้อ 13 — A(B + 3I) = 2I gives det(B + 3I) = 8/2 = 4. That is 4(2(y + 3) + 2x) = 4, so x + y = −2.5.

det A = ``d`` and the 2 of 2I is ``k``. ``check`` tries several x, finds y and rebuilds A."""
from fractions import Fraction

PARAMS = {'d': 2, 'k': 2}
ANSWER = Fraction(-5, 2)
VARIANTS = [{'d': 1}, {'k': 4}, {'d': -4}]


def solve(d, k):
    return Fraction(k ** 3, 8 * d) - 3


def check(d, k):
    det = lambda m: sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3])
                        for i in range(3))
    out = set()
    for x in (0, 1, Fraction(-7, 2)):
        full = lambda y, x=x: ((4, 3, 2), (0, 2, x), (0, -2, y + 3))
        want = Fraction(k ** 3, d)
        y = (want - det(full(0))) / (det(full(1)) - det(full(0)))
        m = full(y)
        # A = k(B + 3I)⁻¹ from cofactors
        A = [[k * (m[(j + 1) % 3][(i + 1) % 3] * m[(j + 2) % 3][(i + 2) % 3]
                   - m[(j + 1) % 3][(i + 2) % 3] * m[(j + 2) % 3][(i + 1) % 3]) / want for j in range(3)] for i in range(3)]
        assert det(A) == d
        out.add(x + y)
    return out.pop() if len(out) == 1 else None
