"""ข้อ 17 — n + 3 is divisible by 11, 12 and 13, so n = 1716 − 3 = 1713 = 14 · 122 + 5.

``check`` searches n; m is the last divisor 14."""
PARAMS = {'m': 14}
ANSWER = 5
VARIANTS = [{'m': 17}]


def solve(m=14):
    return (11 * 12 * 13 - 3) % m


def check(m=14):
    return next(n for n in range(1, 10 ** 5) if (n % 11, n % 12, n % 13) == (8, 9, 10)) % m
