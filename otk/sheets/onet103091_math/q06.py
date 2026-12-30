"""ข้อ 6 — x + 300 > 7x − 300 gives x < 100, so at most 99.

``check`` tries the amounts; w is the 300."""
PARAMS = {'w': 300}
ANSWER = 99
VARIANTS = [{'w': 240}]


def solve(w=300):
    return (2 * w - 1) // 6


def check(w=300):
    return max(x for x in range(1, 1000) if 7 * x >= w and x + w > 7 * x - w)

