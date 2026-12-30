"""ข้อ 14 — Neighbouring circles are multiplied: 4, 6, 9 and 6 · 9.

``check`` tries the corners; b is the 48."""
PARAMS = {'b': 48}
ANSWER = 54
VARIANTS = [{'b': 40}]


def solve(b=48):
    right = 32 // 8
    left = b // 8
    return left * (36 // right)


def check(b=48):
    return next(p * r for t in range(1, 50) for p in range(1, 50) for r in range(1, 50) if 8 * t == 32 and 8 * p == b and t * r == 36)

