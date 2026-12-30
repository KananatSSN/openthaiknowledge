"""ข้อ 6 — 24 corners and 36 edges.

``check`` tries n; c is the number of clay balls and s of sticks."""
PARAMS = {'c': 24, 's': 36}
ANSWER = 12
VARIANTS = [{'c': 20, 's': 30}]


def solve(c=24, s=36):
    return s - c


def check(c=24, s=36):
    return next(n for n in range(3, 100) if 2 * n == c and 3 * n == s)

