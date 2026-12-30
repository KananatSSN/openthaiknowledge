"""ข้อ 11 — abcba with a ≠ 0 and three different digits up to 6: 6 · 6 · 5 = 180.

``check`` tests all five-digit numbers; m is the largest digit."""
PARAMS = {'m': 6}
ANSWER = 180
VARIANTS = [{'m': 4}]


def solve(m=6):
    return m * m * (m - 1)


def check(m=6):
    return sum(s == s[::-1] and len(set(s)) == 3 and int(max(s)) <= m for s in map(str, range(10000, 100000)))
