"""ข้อ 20 — The lowest and the highest mark add up to 207 − 65 = 142 and differ by 16: 79.

``check`` tries the marks; m is the 69."""
PARAMS = {'m': 69}
ANSWER = 79
VARIANTS = [{'m': 67}]


def solve(m=69):
    return (3 * m - 65 + 16) // 2


def check(m=69):
    return next(c for c in range(65, 101) if (c - 16 + 65 + c) / 3 == m)
