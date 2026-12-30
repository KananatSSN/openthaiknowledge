"""ข้อ 13 — Between 351 and 354 and 10 less than 364.

``check`` tests all numbers; m is the 10 missing."""
PARAMS = {'m': 10}
ANSWER = 354
VARIANTS = [{'m': 12}]


def solve(m=10):
    return next(14 * k - m for k in range(1, 40) if 351 <= 14 * k - m <= 354)


def check(m=10):
    found = [n for n in range(1, 600) if -(-n // 5) == 71 and -(-n // 6) == 59 and (n + m) % 14 == 0]
    return found[0] if len(found) == 1 else None

