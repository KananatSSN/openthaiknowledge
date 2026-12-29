"""ข้อ 3 — C₁₁ = −a + 10 = 2 gives a = 8, det A = −15, and (−3)³/(−15) = 1.8.

``check`` finds a by trial and expands down the first column."""
from fractions import Fraction as F

PARAMS = {'cof': 2, 'k': -3}
ANSWER = 1.8
VARIANTS = [{'cof': 5}, {'k': 2}]


def solve(cof=2, k=-3):
    return F(k ** 3, cof - 17)


def check(cof=2, k=-3):
    a = next(a for a in range(-50, 51) if -a + 2 * 5 == cof)
    M = ((1, 0, -1), (3, -1, -2), (2, 5, a))
    det = 0
    for r in range(3):
        p, q = [M[i] for i in range(3) if i != r]
        det += (-1) ** r * M[r][0] * (p[1] * q[2] - p[2] * q[1])
    return k ** 3 / F(det)
