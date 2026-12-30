"""ข้อ 26 — 0 to 10 notes of 100 baht.

``check`` counts the notes of 20 baht; m is the money."""
PARAMS = {'m': 1000}
ANSWER = 11
VARIANTS = [{'m': 1500}]


def solve(m=1000):
    return m // 100 + 1


def check(m=1000):
    return sum((m - 20 * k) % 100 == 0 for k in range(m // 20 + 1))

