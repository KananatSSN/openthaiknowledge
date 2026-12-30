"""ข้อ 9 — 7 must divide (n − 2)², so n leaves 2 with 7; the largest below 100 is 93.

``check`` counts down; limit is the 100."""
PARAMS = {'limit': 100}
ANSWER = 93
VARIANTS = [{'limit': 80}]


def solve(limit=100):
    return (limit - 3) // 7 * 7 + 2


def check(limit=100):
    return next(n for n in range(limit - 1, 0, -1) if ((n - 2) ** 2 + 7 * n) % 7 == 0)

