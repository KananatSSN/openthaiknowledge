"""ข้อ 32 — C = (5, 0) and D = (7, 2).

``check`` finds the whole points of AB that cut it in three."""
PARAMS = {'A': (3, -2), 'B': (9, 4)}
ANSWER = 35
VARIANTS = [{'B': (12, 4)}, {'A': (0, 1)}]


def solve(A=(3, -2), B=(9, 4)):
    C, D = [[a + (b - a) * k / 3 for a, b in zip(A, B)] for k in (1, 2)]
    return C[0] * D[0] + C[1] * D[1]


def check(A=(3, -2), B=(9, 4)):
    def d2(p, q):
        return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    pts = [(x, y) for x in range(-20, 21) for y in range(-20, 21)]
    C = next(p for p in pts if 9 * d2(p, A) == d2(A, B) and 9 * d2(p, B) == 4 * d2(A, B))
    D = next(p for p in pts if 9 * d2(p, B) == d2(A, B) and 9 * d2(p, A) == 4 * d2(A, B))
    return C[0] * D[0] + C[1] * D[1]
