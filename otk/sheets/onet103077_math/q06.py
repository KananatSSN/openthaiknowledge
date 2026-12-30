"""ข้อ 6 — 90 kg give 90/2.5 = 36 bags.

``check`` fills bag by bag; n is the 20."""
PARAMS = {'n': 20}
ANSWER = 36
VARIANTS = [{'n': 25}]


def solve(n=20):
    return n * 9 // 5


def check(n=20):
    rice, bags = 4.5 * n, 0
    while rice > 0:
        rice, bags = rice - 2.5, bags + 1
    return bags

