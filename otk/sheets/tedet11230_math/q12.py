"""ข้อ 12 — a + 1 is divisible by 30.

``check`` tries the numbers; m is the divisor 5."""
PARAMS = {'m': 5}
ANSWER = 29
VARIANTS = [{'m': 7}]


def solve(m=5):
    return 6 * m - 1


def check(m=5):
    return next(a for a in range(1, 1000) if (a % 2, a % 3, a % m) == (1, 2, m - 1))

