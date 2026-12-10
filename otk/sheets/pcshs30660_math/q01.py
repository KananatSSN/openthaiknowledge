"""ข้อ 1.1 — a 24-inch loop gives length + width = 12: (1, 11), …, (6, 6), six rectangles.

The answer is the count. ``check`` lists every pair of whole sides."""

PARAMS = {'p': 24}
ANSWER = 6
VARIANTS = [{'p': 30}, {'p': 40}, {'p': 10}]


def solve(p=24):
    return (p // 2) // 2 if p % 2 == 0 else 0


def check(p=24):
    return len({tuple(sorted((a, b))) for a in range(1, p) for b in range(1, p) if 2 * (a + b) == p})
