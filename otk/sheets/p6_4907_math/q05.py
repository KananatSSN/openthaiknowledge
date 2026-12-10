"""ข้อ 5 — figure n has 2n base squares and one on top, 2n + 1 in all, so figure 10 has 21 (option 2).

The answer is the count for figure n. ``check`` builds the squares as cells."""

PARAMS = {'n': 10}
ANSWER = 21
VARIANTS = [{'n': 15}, {'n': 4}, {'n': 33}]
NOTE = 'The pattern is read from the figure: 3, 5, 7, 9 squares.'


def solve(n=10):
    return 2 * n + 1


def check(n=10):
    cells = {(i, 0) for i in range(2 * n)} | {(n, 1)}
    return len(cells)
