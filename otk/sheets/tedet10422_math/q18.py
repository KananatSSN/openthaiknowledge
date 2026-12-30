"""ข้อ 18 — 15 cups are moved.

``check`` moves the cups; n is the number of times."""
PARAMS = {'n': 5}
ANSWER = 6
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 3 * n % 10 + 1


def check(n=5):
    cups = list(range(1, 11))
    for _ in range(n):
        cups = cups[3:] + cups[:3]
    return cups[0]

