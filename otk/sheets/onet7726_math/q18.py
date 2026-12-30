"""ข้อ 18 — The digits are 5 and 3: 53.

``check`` tries the numbers; s is the 8."""
PARAMS = {'s': 8}
ANSWER = 53
VARIANTS = [{'s': 14}]


def solve(s=8):
    return 10 * (s // 2 + 1) + s // 2 - 1


def check(s=8):
    return next(n for n in range(10, 100) if n // 10 + n % 10 == s and n // 10 - n % 10 == 2)

