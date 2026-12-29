"""ข้อ 31 — (n − 3)(n − 4) = 20 gives n = 8, not 12; the other three are right.

``check`` computes each statement."""
from math import comb, perm

PARAMS = {'c': 20}
ANSWER = '2'
VARIANTS = [{'c': 72}]


def solve(c=20):
    return 'ไม่มี' if 9 * 8 == c else '2'


def check(c=20):
    t = (sum(comb(5, k) for k in range(6)) == 32, [n for n in range(5, 60) if perm(n, 5) == c * perm(n, 3)] == [12],
         comb(10, 5) + comb(10, 4) == comb(11, 5), sum((5 * i - 3) ** 2 for i in range(1, 6)) == 970)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
