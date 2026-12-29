"""ข้อ 3 — B = [[6 − 8, −5 − 9], [3 − 1, −1 + 5]] = [[−2, −14], [2, 4]]: 4 + 196 + 4 + 16 = 220.

``check`` uses Σ(c + d)² = Σc² + 2Σcd + Σd²."""
PARAMS = {'c': 6}
ANSWER = 220
VARIANTS = [{'c': 7}]


def solve(c=6):
    C, D = ((c, -5), (3, -1)), ((-8, -1), (-9, 5))
    return sum((C[i][j] + D[j][i]) ** 2 for i in (0, 1) for j in (0, 1))


def check(c=6):
    C, Dt = (c, -5, 3, -1), (-8, -9, -1, 5)
    return sum(x * x for x in C) + 2 * sum(x * y for x, y in zip(C, Dt)) + sum(y * y for y in Dt)
