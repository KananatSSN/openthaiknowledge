"""ข้อ 15 — 100 − 13 − 31 − 26 = 30%.

``check`` counts the pupils; b is the 31%."""
PARAMS = {'b': 31}
ANSWER = 90
VARIANTS = [{'b': 33}]


def solve(b=31):
    return 300 * (100 - 13 - b - 2 * 13) // 100


def check(b=31):
    ab, bb = 300 * 13 // 100, 300 * b // 100
    return next(n for n in range(301) if ab + bb + 2 * ab + n == 300)

