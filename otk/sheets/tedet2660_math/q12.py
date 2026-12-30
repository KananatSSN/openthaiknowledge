"""ข้อ 12 — The middle digit is 5, the others are 4 away.

``check`` tests all numbers; d is the difference 8."""
PARAMS = {'d': 8}
ANSWER = 951
VARIANTS = [{'d': 6}]


def solve(d=8):
    m, s = 15 // 3, d // 2
    return 100 * (m + s) + 10 * m + m - s


def check(d=8):
    found = [v for v in range(100, 1000) if v // 100 - v // 10 % 10 == v // 10 % 10 - v % 10 > 0 and sum(map(int, str(v))) == 15 and v // 100 - v % 10 == d]
    return found[0] if len(found) == 1 else None

