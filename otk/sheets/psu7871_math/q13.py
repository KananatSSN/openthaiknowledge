"""ข้อ 13 — L ⊥ 3x − 4y = 2567 is 4x + 3y = k; distance 1 from (4, −2) gives k = 5 or 15 and distance 4 from (3, −9) gives k = 5 or −35,
so L: 4x + 3y = 5. Of the options, (3, −5) is farthest (8/5).

The answer is the farthest option. ``solve`` intersects the two candidate sets of k; ``check`` scans k in quarters."""

from fractions import Fraction

PARAMS = {'line': (3, -4), 'p1': (4, -2), 'd1': 1, 'p2': (3, -9), 'd2': 4, 'opts': ((3, -4), (3, -5), (4, -5), (5, -3), (5, -4))}
ANSWER = 2
VARIANTS = [{'opts': ((0, 0), (1, 1), (2, 2), (-5, 0), (3, 3))}, {'opts': ((5, -4), (5, -3), (4, -5), (3, -5), (3, -4))}, {'opts': ((10, 10), (3, -5), (-10, 0), (0, 0), (1, -1))}]


def solve(line=(3, -4), p1=(4, -2), d1=1, p2=(3, -9), d2=4, opts=((3, -4), (3, -5), (4, -5), (5, -3), (5, -4))):
    import math
    n = (-line[1], line[0])                         # L's normal is the given line's direction
    L = math.hypot(*n)
    ks = lambda P, d: {n[0] * P[0] + n[1] * P[1] + s * d * L for s in (1, -1)}
    k = (ks(p1, d1) & ks(p2, d2)).pop()
    dist = [abs(n[0] * x + n[1] * y - k) / L for x, y in opts]
    return dist.index(max(dist)) + 1


def check(line=(3, -4), p1=(4, -2), d1=1, p2=(3, -9), d2=4, opts=((3, -4), (3, -5), (4, -5), (5, -3), (5, -4))):
    n = (-line[1], line[0])
    n2 = n[0] ** 2 + n[1] ** 2
    good = [Fraction(i, 4) for i in range(-2000, 2001)
            if (n[0] * p1[0] + n[1] * p1[1] - Fraction(i, 4)) ** 2 == d1 * d1 * n2
            and (n[0] * p2[0] + n[1] * p2[1] - Fraction(i, 4)) ** 2 == d2 * d2 * n2]
    k = good[0]
    d2s = [(n[0] * x + n[1] * y - k) ** 2 for x, y in opts]
    return d2s.index(max(d2s)) + 1
