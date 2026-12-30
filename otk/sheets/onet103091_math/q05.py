"""ข้อ 5 — 40 coins: 11 + 2y + 9 + 8 = 40, so y = 6.

``check`` tries y; money is the 200."""
PARAMS = {'money': 200}
ANSWER = 6
VARIANTS = [{'money': 220}]


def solve(money=200):
    return (money // 5 - 28) // 2


def check(money=200):
    return next(y for y in range(100) if 5 * sum(k * n for k, n in enumerate((10, 11, y, 3, 2))) == money)

