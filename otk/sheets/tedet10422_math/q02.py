"""ข้อ 2 — 98 = 7 · 14.

``check`` goes through the multiples; d is the divisor."""
PARAMS = {'d': 7}
ANSWER = 9
VARIANTS = [{'d': 4}]


def solve(d=7):
    good = [t for t in range(1, 10) if (10 * t + 8) % d == 0 and (10 * t + 8) // d > 9]
    return max(good)


def check(d=7):
    good = [d * n for n in range(10, 99) if d * n < 100 and d * n % 10 == 8]
    return good[-1] // 10

