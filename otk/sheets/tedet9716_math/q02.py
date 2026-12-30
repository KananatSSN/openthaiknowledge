"""ข้อ 2 — 4 · 10¹⁰ · 25 = 10¹².

``check`` computes the whole numbers; e is the exponent 10."""
PARAMS = {'e': 10}
ANSWER = 12
VARIANTS = [{'e': 7}]


def solve(e=10):
    return e + 2


def check(e=10):
    n = (10 ** e + 25) ** 2 - (10 ** e - 25) ** 2
    return next(k for k in range(100) if 10 ** k == n)

