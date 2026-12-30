"""ข้อ 24 — Picture 9: 1 + 2 + … + 8.

``check`` builds the pictures; b is the number of black marbles."""
PARAMS = {'b': 19}
ANSWER = 36
VARIANTS = [{'b': 15}]


def solve(b=19):
    n = (b - 1) // 2
    return n * (n - 1) // 2


def check(b=19):
    n = 1
    while True:
        spots = {(x, y) for x in range(n + 1) for y in range(n + 1 - x)}
        black = {(x, y) for x, y in spots if x == 0 or y == 0}
        if len(black) == b:
            return len(spots - black)
        n += 1

