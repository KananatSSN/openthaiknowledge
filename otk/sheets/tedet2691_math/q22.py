"""ข้อ 22 — Every layer has one black triangle more: 2 + 3 + … + 8.

``check`` counts black and white; n is the last figure."""
PARAMS = {'n': 7}
ANSWER = 35
VARIANTS = [{'n': 9}]


def solve(n=7):
    return sum(k + 1 for k in range(1, n + 1))


def check(n=7):
    black = white = 0
    for k in range(1, n + 1):
        for layer in range(1, k + 2):
            black += layer
            white += layer - 1
    return black - white

