"""ข้อ 5 — 12 and 8.

``check`` counts the edges with Euler's formula; n is the number of sides of the base."""
PARAMS = {'n': 4}
ANSWER = 20
VARIANTS = [{'n': 5}]


def solve(n=4):
    return 3 * n + 2 * n


def check(n=4):
    prism = 2 * n + (n + 2) - 2
    pyramid = (n + 1) + (n + 1) - 2
    return prism + pyramid

