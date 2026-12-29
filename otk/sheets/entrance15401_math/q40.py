"""ข้อ 40 — The square has the area 2 and the circle π. The others are 180, C(25, 12)(2x)¹³(3y)¹², 12 and n = 40.

``check`` counts, and expands the power."""
from itertools import permutations
from math import comb, isclose, pi

PARAMS = {'d': 2}                               # the diagonal
ANSWER = '3'
VARIANTS = [{'d': 1}]


def solve(d=2):
    return '3' if d * d / 2 == 2 else 'ไม่มี'


def check(d=2):
    one = len(set(permutations('กนกนคร'))) == 720
    x, y = 2, 3                                 # the 13th factor row at one point: (a + b)²⁵ in falling powers of a = 2x
    a, b = 2 * x, 3 * y
    two = comb(25, 12) * a ** (25 - 12) * b ** 12 == comb(25, 12) * a ** 12 * b ** 13
    n = 400                                     # |u| + |v| < d/2 on a grid over the square around the circle
    inside = sum(abs(2 * i + 1 - n) + abs(2 * j + 1 - n) < d / 2 * n for i in range(n) for j in range(n))
    three = isclose(inside * 4 / n ** 2 / pi, 2 / pi, rel_tol=0.02)
    seats = [p for p in permutations(range(1, 5)) if 1 in (p[0], p[-1])]        # 0 is the husband, 1 the wife
    four = len(seats) == 24
    five = [m for m in range(1, 100) if (m + 1) * m == 1640] == [41]
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v) or 'ไม่มี'
