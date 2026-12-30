"""ข้อ 5 — 9, 18, …, 72.

``check`` forms all pairs; t is the largest digit allowed."""
PARAMS = {'t': 9}
ANSWER = 324
VARIANTS = [{'t': 8}]


def solve(t=9):
    return 9 * sum(range(1, t))


def check(t=9):
    return sum({abs((10 * a + b) - (10 * b + a)) for a in range(1, t + 1) for b in range(1, t + 1) if a != b})

