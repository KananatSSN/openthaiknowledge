"""ข้อ 15 — 8400 + 20y = 9000 gives y = 30 and x = 40: 10 more with a round neck.

``check`` tries the numbers; s is the 9000."""
PARAMS = {'s': 9000}
ANSWER = 10
VARIANTS = [{'s': 9200}]


def solve(s=9000):
    y = (s - 120 * 70) // 20
    return 70 - 2 * y


def check(s=9000):
    return next(x - (70 - x) for x in range(71) if 120 * x + 140 * (70 - x) == s)

