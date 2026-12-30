"""ข้อ 10 — b + 2g = 1750 and b + g = 1200.

``check`` tries the number of girls; i is the increase."""
PARAMS = {'i': 35}
ANSWER = 550
VARIANTS = [{'i': 30}]


def solve(i=35):
    return 50 * i - 1200


def check(i=35):
    return next(g for g in range(0, 1201, 25) if (1200 - g) % 50 == 0 and (1200 - g) // 50 + g // 25 == i)

