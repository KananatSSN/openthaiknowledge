"""ข้อ 6 — 9.2 − 25 · 0.33 = 0.95.

``check`` takes the bowls out one by one, in grams; b is the 25."""
PARAMS = {'b': 25}
ANSWER = 0.95
TOL = 1e-09
VARIANTS = [{'b': 20}]


def solve(b=25):
    return round(9.2 - 0.33 * b, 9)


def check(b=25):
    g = 9200
    for _ in range(b):
        g -= 330
    return g / 1000

