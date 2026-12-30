"""ข้อ 18 — 55 coins.

``check`` puts down row after row; n is the step."""
PARAMS = {'n': 10}
ANSWER = 275
VARIANTS = [{'n': 12}]


def solve(n=10):
    return 5 * n * (n + 1) // 2


def check(n=10):
    coins = 0
    for row in range(1, n + 1):
        coins += row
    return sum(5 for _ in range(coins))

