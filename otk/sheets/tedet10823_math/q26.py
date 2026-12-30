"""ข้อ 26 — m = 3, and n² = 48n gives n = 48.

``check`` tests the integers; c is the 4."""
PARAMS = {'c': 4}
ANSWER = 45
VARIANTS = [{'c': 2}]


def solve(c=4):
    return 4 * 3 * c - 3


def check(c=4):
    m = next(m for m in range(1, 100) if (2 * m) ** 2 == 4 * 3 * m)
    n = next(n for n in range(1, 1000) if n * n == 4 * m * n * c)
    return n - m

