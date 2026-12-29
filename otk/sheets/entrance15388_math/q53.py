"""ข้อ 53 — 6/9 + 15d = 1 gives d = 1/45, and the even faces have 3/9 + 9d.

``check`` tries the common difference."""
from fractions import Fraction as F

PARAMS = {'a': F(1, 9)}
ANSWER = F(8, 15)
VARIANTS = [{'a': F(1, 12)}, {'a': F(1, 6)}]


def solve(a=F(1, 9)):
    return 3 * a + 9 * (1 - 6 * a) / 15


def check(a=F(1, 9)):
    p = next(q for q in ([a + i * F(k, 180) for i in range(6)] for k in range(-40, 41)) if sum(q) == 1)
    return p[1] + p[3] + p[5]
