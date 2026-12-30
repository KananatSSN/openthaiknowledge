"""ข้อ 29 — 7 × 7 + 6 × 6.

``check`` adds the rows; n is the number of the figure."""
PARAMS = {'n': 6}
ANSWER = 85
VARIANTS = [{'n': 7}]


def solve(n=6):
    return (n + 1) ** 2 + n ** 2


def check(n=6):
    return sum(n + 1 if row % 2 == 0 else n for row in range(2 * n + 1))

