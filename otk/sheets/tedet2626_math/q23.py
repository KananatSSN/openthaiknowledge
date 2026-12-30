"""ข้อ 23 — 6 · 5 · 4/6.

``check`` lists the triples; n is the 6 dots."""
PARAMS = {'n': 6}
ANSWER = 20
VARIANTS = [{'n': 7}]


def solve(n=6):
    return n * (n - 1) * (n - 2) // 6


def check(n=6):
    return sum(bin(m).count('1') == 3 for m in range(2 ** n))

