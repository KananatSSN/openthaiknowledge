"""ข้อ 17 — 81 white and 40 black.

``check`` draws the picture; n is its number."""
PARAMS = {'n': 9}
ANSWER = 41
VARIANTS = [{'n': 10}]


def solve(n=9):
    return abs(n * n - 4 * (n + 1))


def check(n=9):
    dots = [(x in (0, n + 1)) or (y in (0, n + 1)) for x in range(n + 2) for y in range(n + 2)]
    return abs(dots.count(True) - dots.count(False))

