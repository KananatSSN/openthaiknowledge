"""ข้อ 13 — 8(n + 2) + 12n = 296 gives n = 14.

``check`` tries the numbers; s is the 296."""
PARAMS = {'s': 296}
ANSWER = 14
VARIANTS = [{'s': 316}]


def solve(s=296):
    return (s - 16) // 20


def check(s=296):
    return next(n for n in range(100) if 8 * (n + 2) + 12 * n == s)

