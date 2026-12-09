"""ข้อ 5 — y = 7 meets the other lines at x = 3 and x = −3, and they meet each other at (1, 3): base 6, height 4, area 12.

The answer is the area. Lines are (m, c) for y = mx + c and ``h`` for y = h. ``check`` uses the shoelace formula on the corners."""

from fractions import Fraction

PARAMS = {'h': 7, 'l1': (2, 1), 'l2': (-1, 4)}
ANSWER = 12
VARIANTS = [{'h': 9}, {'l1': (1, 1)}, {'l2': (-3, 7)}]


def solve(h=7, l1=(2, 1), l2=(-1, 4)):
    x1 = Fraction(h - l1[1], l1[0])
    x2 = Fraction(h - l2[1], l2[0])
    xm = Fraction(l2[1] - l1[1], l1[0] - l2[0])
    ym = l1[0] * xm + l1[1]
    v = abs(x1 - x2) * abs(h - ym) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(h=7, l1=(2, 1), l2=(-1, 4)):
    def meet(a, b):
        (m1, c1), (m2, c2) = a, b
        x = Fraction(c2 - c1, m1 - m2)
        return (x, m1 * x + c1)

    P = [meet(l1, (0, h)), meet(l2, (0, h)), meet(l1, l2)]
    v = abs(sum(P[i][0] * P[(i + 1) % 3][1] - P[(i + 1) % 3][0] * P[i][1] for i in range(3))) / 2
    return int(v) if v.denominator == 1 else float(v)
