"""ข้อ 23 — A = 0, B = 2870 − 5 = 2865, C = 5050, D = 2: 7917.

``n`` are the last k of A, B and C. ``check`` adds the terms."""
PARAMS = {'n': (1000, 20, 100)}
ANSWER = 7917
VARIANTS = [{'n': (999, 20, 100)}, {'n': (10, 5, 10)}, {'n': (7, 12, 50)}]


def solve(n):
    a, b, c = n
    return -(a % 2) + b * (b + 1) * (2 * b + 1) // 6 - 5 + c * (c + 1) // 2 + 2


def check(n):
    a, b, c = n
    return (sum((-1) ** k for k in range(1, a + 1)) + sum(k * k for k in range(3, b + 1)) + sum(range(1, c + 1))
            + sum(2 * 0.5 ** k for k in range(1, 80)))
