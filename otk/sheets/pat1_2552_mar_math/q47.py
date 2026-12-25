"""ข้อ 47 — the squares leave 0, 1, 4, 9, 5 or 3 when divided by 11, never 7.

11 is ``m``. The answer lists the choices 1, 3, 5, 7 that cannot be. ``check`` squares many numbers."""
PARAMS = {'m': 11}
ANSWER = (4,)
VARIANTS = [{'m': 13}, {'m': 8}, {'m': 6}]


def solve(m):
    left = {k * k % m for k in range(m // 2 + 1)}         # n and m − n leave the same
    return tuple(i for i, r in enumerate((1, 3, 5, 7), 1) if r not in left)


def check(m):
    return tuple(i for i, r in enumerate((1, 3, 5, 7), 1) if not any((n * n - r) % m == 0 for n in range(1, 500) if n * n >= r) or r >= m)
