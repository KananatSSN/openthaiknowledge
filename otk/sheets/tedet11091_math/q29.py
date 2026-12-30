"""ข้อ 29 — Squares of three sizes, three kites, and an isosceles trapezium.

``check`` moves every shape around; w is the number of dots in a row."""
from fractions import Fraction
from itertools import combinations, permutations, product

PARAMS = {'w': 4}
ANSWER = 7
VARIANTS = [{'w': 3}]


def solve(w=4):
    dots = list(product(range(w), range(3)))
    kinds = set()
    for a, c in combinations(dots, 2):
        for b, d in combinations(dots, 2):
            u, v = (c[0] - a[0], c[1] - a[1]), (d[0] - b[0], d[1] - b[1])
            side = [u[0] * (p[1] - a[1]) - u[1] * (p[0] - a[0]) for p in (b, d)]
            other = [v[0] * (p[1] - b[1]) - v[1] * (p[0] - b[0]) for p in (a, c)]
            if u[0] * v[0] + u[1] * v[1] == 0 and side[0] * side[1] < 0 and other[0] * other[1] < 0:
                far = [[(p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 for q in (a, b, c, d)] for p in (a, b, c, d)]
                kinds.add(min(tuple(far[i][j] for i in o for j in o) for o in permutations(range(4))))
    return len(kinds)


def check(w=4):
    dots = list(product(range(w), range(3)))
    kinds = set()
    for four in combinations(dots, 4):
        for b in four[1:]:
            # diagonals from the first dot to b, and between the other two
            a = four[0]
            c, d = (p for p in four[1:] if p != b)
            u, v = (b[0] - a[0], b[1] - a[1]), (d[0] - c[0], d[1] - c[1])
            if u[0] * v[0] + u[1] * v[1]:
                continue
            # where the diagonals meet: a + s u = c + t v
            s = Fraction((c[0] - a[0]) * u[0] + (c[1] - a[1]) * u[1], u[0] ** 2 + u[1] ** 2)
            t = Fraction((a[0] - c[0]) * v[0] + (a[1] - c[1]) * v[1], v[0] ** 2 + v[1] ** 2)
            if 0 < s < 1 and 0 < t < 1:
                m, n = u[0] ** 2 + u[1] ** 2, v[0] ** 2 + v[1] ** 2
                kinds.add(tuple(sorted([(m, min(s, 1 - s)), (n, min(t, 1 - t))])))
    return len(kinds)

