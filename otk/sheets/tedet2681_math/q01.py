"""ข้อ 1 — 968 to 999.

``check`` divides every three-digit number; d is the divisor."""
PARAMS = {'d': 88}
ANSWER = 31
VARIANTS = [{'d': 90}]


def solve(d=88):
    low = 11 * d
    return min(low + d - 1, 999) - low


def check(d=88):
    fit = [n for n in range(100, 1000) if n // d == 11]
    return max(fit) - min(fit)

