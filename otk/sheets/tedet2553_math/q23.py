"""ข้อ 23 — 32 · 10¹⁰ + 2¹⁵.

``check`` writes the number out; n is the power 15."""
PARAMS = {'n': 15}
ANSWER = 12
VARIANTS = [{'n': 18}]


def solve(n=15):
    return 10 + len(str(2 ** (n - 10)))


def check(n=15):
    x, k = 2 ** n * (5 ** 10 + 1), 0
    while x:
        x //= 10
        k += 1
    return k

