"""ข้อ 6 — (x − 1)(y − 2) = 2 with x < y gives x = 2, y = 4, so x² + y² = 20.

kx + y = xy. ``check`` searches."""

PARAMS = {'k': 2}
ANSWER = 20
VARIANTS = [{'k': 3}, {'k': 5}, {'k': 7}]


def solve(k=2):
    pairs = [(d + 1, k // d + k) for d in range(1, k + 1) if k % d == 0]     # (x − 1)(y − k) = k
    return sum(x * x + y * y for x, y in pairs if x < y)


def check(k=2):
    return sum(x * x + y * y for y in range(1, 200) for x in range(1, y) if k * x + y == x * y)
