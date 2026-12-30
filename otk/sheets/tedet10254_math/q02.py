"""ข้อ 2 — Pictures 1 and 5.

``check`` compares sides and corners in both directions; p lists the corners."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'p': [[(0, 0), (2, 0), (2, 2), (8, 2), (8, 9), (6, 9), (6, 7), (0, 7)], [(0, 0), (4, 0), (6, 2), (6, 6), (2, 6), (0, 4)], [(0, 0), (6, 0), (6, 2), (4, 2), (4, 5), (2, 5), (2, 2), (0, 2)], 'star', [(3, 0), (12, 0), (9, 6), (0, 6)]]}
ANSWER = 6
VARIANTS = [{'p': [[(0, 0), (4, 0), (6, 2), (6, 6), (2, 6), (0, 4)], [(0, 0), (4, 0), (6, 2), (6, 6), (2, 6), (0, 4)], [(0, 0), (6, 0), (6, 2), (4, 2), (4, 5), (2, 5), (2, 2), (0, 2)], 'star', [(3, 0), (12, 0), (9, 6), (0, 6)]]}]


def solve(p=[[(0, 0), (2, 0), (2, 2), (8, 2), (8, 9), (6, 9), (6, 7), (0, 7)], [(0, 0), (4, 0), (6, 2), (6, 6), (2, 6), (0, 4)], [(0, 0), (6, 0), (6, 2), (4, 2), (4, 5), (2, 5), (2, 2), (0, 2)], 'star', [(3, 0), (12, 0), (9, 6), (0, 6)]]):
    def mirror(q):
        # try the axis between any two corners that change places, and the axis through two corners
        if q == 'star':
            return True
        for a, b in permutations(q, 2):
            for kind in (0, 1):
                if kind == 0:
                    m, n = (Fraction(a[0] + b[0], 2), Fraction(a[1] + b[1], 2)), (b[0] - a[0], b[1] - a[1])
                else:
                    m, n = a, (a[1] - b[1], b[0] - a[0])
                size = n[0] ** 2 + n[1] ** 2
                image = set()
                for x, y in q:
                    k = 2 * Fraction((x - m[0]) * n[0] + (y - m[1]) * n[1]) / size
                    image.add((x - k * n[0], y - k * n[1]))
                if image == set(q):
                    return True
        return False


    return sum(k for k, q in enumerate(p, 1) if not mirror(q))


def check(p=[[(0, 0), (2, 0), (2, 2), (8, 2), (8, 9), (6, 9), (6, 7), (0, 7)], [(0, 0), (4, 0), (6, 2), (6, 6), (2, 6), (0, 4)], [(0, 0), (6, 0), (6, 2), (4, 2), (4, 5), (2, 5), (2, 2), (0, 2)], 'star', [(3, 0), (12, 0), (9, 6), (0, 6)]]):
    def mirror(q):
        if q == 'star':
            return True
        n = len(q)
        edge = [(q[(k + 1) % n][0] - q[k][0], q[(k + 1) % n][1] - q[k][1]) for k in range(n)]
        row = []
        for k in range(n):
            (a, b), (c, d) = edge[k], edge[(k + 1) % n]
            row += [('side', a * a + b * b), ('corner', a * c + b * d, a * d - b * c)]
        back = row[::-1]
        return any(back[k:] + back[:k] == row for k in range(2 * n))


    return sum(k for k, q in enumerate(p, 1) if not mirror(q))

