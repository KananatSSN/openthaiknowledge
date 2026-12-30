"""ข้อ 24 — Two touching faces have 7 dots together: 3 · 3 · 16 · 7 = 1008.

``check`` takes the outside away from all the dots; n is the 4 dice in a row."""
PARAMS = {'n': 4}
ANSWER = 1008
VARIANTS = [{'n': 3}]


def solve(n=4):
    return 3 * (n - 1) * n * n * 7


def check(n=4):
    return n ** 3 * sum(range(1, 7)) - n * n * sum(range(1, 7))

