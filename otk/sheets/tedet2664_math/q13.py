"""ข้อ 13 — 800 won are left.

``check`` tries the numbers of coins; t is the 13 coins of 10 won."""
PARAMS = {'t': 13}
ANSWER = 8
VARIANTS = [{'t': 23}]


def solve(t=13):
    return (2930 - 2000 - 10 * t) // 100


def check(t=13):
    return next(n for n in range(30) if 2 * 1000 + 100 * n + 10 * t == 2930)

