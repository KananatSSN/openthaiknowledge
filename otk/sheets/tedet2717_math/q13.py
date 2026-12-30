"""ข้อ 13 — ABE and DCE, ABC and DCB, ABD and DCA.

``check`` compares the sides of all triangles in another way; t and b are the parallel sides."""
import math
from fractions import Fraction
from itertools import combinations

PARAMS = {'t': 2, 'b': 6}
ANSWER = 3
VARIANTS = [{'t': 6, 'b': 6}]


def solve(t=2, b=6):
    h = 4
    e = (Fraction(b, 2), Fraction(h * b, t + b))              # where the diagonals meet
    s = Fraction(b - t, 2)
    p = {'A': (s, h), 'B': (0, 0), 'C': (b, 0), 'D': (s + t, h), 'E': e}
    sides = lambda name: sorted((p[x][0] - p[y][0]) ** 2 + (p[x][1] - p[y][1]) ** 2 for x, y in combinations(name, 2))
    return sum(sides(x) == sides(y) for x, y in combinations(('ABE', 'BCE', 'CDE', 'DAE', 'ABC', 'BCD', 'CDA', 'DAB'), 2))


def check(t=2, b=6):
    slant = math.hypot((b - t) / 2, 4)
    diagonal = math.hypot((b + t) / 2, 4)
    low, high = diagonal * b / (b + t), diagonal * t / (b + t)      # the parts of a diagonal
    tri = [(high, low, slant)] * 2 + [(low, low, b), (high, high, t)] + [(slant, b, diagonal)] * 2 + [(slant, t, diagonal)] * 2
    tri = [tuple(round(x, 9) for x in sorted(x)) for x in tri]
    return sum(tri.count(x) * (tri.count(x) - 1) // 2 for x in set(tri))

