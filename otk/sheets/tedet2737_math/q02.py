"""ข้อ 2 — 25 to 30.

``check`` solves the inequalities; u is the 90."""
PARAMS = {'u': 90}
ANSWER = 6
VARIANTS = [{'u': 96}]


def solve(u=90):
    return sum(2 * (n + 5) >= 60 and 45 < 3 * n <= u for n in range(1, u))


def check(u=90):
    low = max(60 // 2 - 5, 45 // 3 + 1)
    return u // 3 - low + 1

