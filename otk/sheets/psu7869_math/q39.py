"""ข้อ 39 — square ABCD with B(0, 2), C(3, 0), D(5, 3): A = B + D − C = (2, 5), so x + y = 7.

The answer is x + y. ``check`` searches lattice points A that make a square."""

PARAMS = {'B': (0, 2), 'C': (3, 0), 'D': (5, 3)}
ANSWER = 7
VARIANTS = [{'B': (1, 1), 'C': (3, 0), 'D': (4, 2)}, {'B': (0, 0), 'C': (1, 0), 'D': (1, 1)}, {'B': (-1, 4), 'C': (2, 0), 'D': (6, 3)}]


def solve(B=(0, 2), C=(3, 0), D=(5, 3)):
    return B[0] + D[0] - C[0] + B[1] + D[1] - C[1]


def check(B=(0, 2), C=(3, 0), D=(5, 3)):
    d2 = lambda p, q: (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2
    for x in range(-30, 31):
        for y in range(-30, 31):
            A = (x, y)
            if d2(A, B) == d2(B, C) == d2(C, D) == d2(D, A) and d2(A, C) == d2(B, D):
                return x + y
    return None
