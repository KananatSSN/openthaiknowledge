"""ข้อ 34 — 9 first digits, 9 different tens digits and 0 or 5 at the end.

``check`` goes through the numbers from 100 to 999."""
PARAMS = {'by': 5}
ANSWER = 162
VARIANTS = [{'by': 10}, {'by': 2}]


def solve(by=5):
    return 9 * 9 * (10 // by)


def check(by=5):
    return sum(n % by == 0 and n // 100 != n // 10 % 10 for n in range(100, 1000))
