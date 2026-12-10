"""ข้อ 13 — n(n − 3)/2 = 35 gives n = 10: 8 × 180 = 1440°.

The answer is the angle sum. ``check`` tries n."""

PARAMS = {'d': 35}
ANSWER = 1440
VARIANTS = [{'d': 20}, {'d': 54}, {'d': 9}]


def solve(d=35):
    import math
    n = (3 + math.isqrt(9 + 8 * d)) // 2
    return (n - 2) * 180


def check(d=35):
    n = next(n for n in range(3, 100) if n * (n - 3) == 2 * d)
    return sum(180 for _ in range(n - 2))
