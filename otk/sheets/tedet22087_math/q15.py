"""ข้อ 15 — 1 + 2 + … + 13.

``check`` counts the squares below the diagonal; n is the figure."""
PARAMS = {'n': 13}
ANSWER = 91
VARIANTS = [{'n': 12}]


def solve(n=13):
    return n * (n + 1) // 2


def check(n=13):
    return sum(y <= x for x in range(n) for y in range(n))

