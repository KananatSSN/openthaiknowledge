"""ข้อ 34 — x − y = 3 and x² + y² = 117 give y = 6, x = 9; the larger is 9 (option 3).

The answer is the larger number for difference d and square sum Q. ``check`` tries y."""

PARAMS = {'d': 3, 'Q': 117}
ANSWER = 9
VARIANTS = [{'d': 1, 'Q': 25}, {'d': 2, 'Q': 52}, {'d': 7, 'Q': 289}]


def solve(d=3, Q=117):
    import math
    # 2y^2 + 2dy + d^2 - Q = 0
    disc = 4 * d * d - 8 * (d * d - Q)
    y = (-2 * d + math.sqrt(disc)) / 4
    v = y + d
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(d=3, Q=117):
    for y in range(1, 10000):
        if y * y + (y + d) ** 2 == Q:
            return y + d
    return None
