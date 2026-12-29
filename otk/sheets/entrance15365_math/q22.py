"""ข้อ 22 — ก x(x − 1)² = −4 only at x = −1; ข b = −1 and a = −3, so |a + b| = 4.

``check`` scans for x and tries whole a, b."""
from fractions import Fraction as F

PARAMS = {'within': 2, 'least': 2}
ANSWER = 'ก, ข'
VARIANTS = [{'within': 0.5}, {'least': 5}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(within=2, least=2):
    return _label(1 <= within, 4 >= least)


def check(within=2, least=2):
    def f(x):
        M = ((x, x, x), (1, x, x), (1, 1, x))
        return sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3])
                   for i in range(3)) + 4
    roots = {F(k, 8) for k in range(-400, 401) if f(F(k, 8)) == 0}
    turns = sum(f(F(k, 8) - F(1, 16)) * f(F(k, 8) + F(1, 16)) < 0 for k in range(-400, 401))
    assert turns == len(roots) == 1
    pairs = [(a, b) for a in range(-30, 31) for b in range(-30, 31)
             if (a, 2, 2 * b, 3) == (3 * b, -2 * b, -2 * b * b, a * b)]
    return _label(all(abs(x) <= within for x in roots), all(abs(a + b) >= least for a, b in pairs))
