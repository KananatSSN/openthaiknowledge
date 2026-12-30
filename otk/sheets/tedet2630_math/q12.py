"""ข้อ 12 — 3 + 4 = 7.

``check`` tries the ages; s is the sum 7 of the digits."""
PARAMS = {'s': 7}
ANSWER = 34
VARIANTS = [{'s': 9}]


def solve(s=7):
    found = [10 * t + s - t for t in range(3, 10, 2) if t < s - t < 10]
    return found[0]


def check(s=7):
    return next(v for v in range(20, 100) if v // 10 % 2 and v // 10 < v % 10 and v // 10 + v % 10 == s)

