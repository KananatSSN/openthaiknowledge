"""ข้อ 18 — the best corner is (5, 5): 50 + 75.

``check`` tries all whole numbers."""
PARAMS = {'p': (10, 15)}
ANSWER = 125
VARIANTS = [{'p': (15, 10)}, {'p': (30, 10)}]


def solve(p=(10, 15)):
    return max(p[0] * x + p[1] * y for x, y in ((0, 0), (0, 5), (5, 5), (6, 4), (8, 0)))


def check(p=(10, 15)):
    return max(p[0] * x + p[1] * y for x in range(20) for y in range(6) if x + y <= 10 and 2 * x + y <= 16)
