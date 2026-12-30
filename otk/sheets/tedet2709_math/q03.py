"""ข้อ 3 — 4 + 3n is more than 168 − 2n from n = 33.

``check`` reads the table pair by pair; b is the first lower number."""
PARAMS = {'b': 168}
ANSWER = 205
VARIANTS = [{'b': 170}]


def solve(b=168):
    n = (b - 4) // 5 + 1
    return 4 + 3 * n + b - 2 * n


def check(b=168):
    a = 4
    while a <= b:
        a, b = a + 3, b - 2
    return a + b

