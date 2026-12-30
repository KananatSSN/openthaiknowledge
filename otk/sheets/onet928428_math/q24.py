"""ข้อ 24 — (2 · 31 + 2 · 35 + 38)/5 = 34.

``check`` balances the differences from the answer; e is the 38."""
PARAMS = {'e': 38}
ANSWER = 34
VARIANTS = [{'e': 43}]


def solve(e=38):
    return (62 + 70 + e) / 5


def check(e=38):
    return next(m / 10 for m in range(1, 1000) if 2 * (310 - m) + 2 * (350 - m) + 10 * e - m == 0)

