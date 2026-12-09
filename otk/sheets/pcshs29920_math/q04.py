"""ข้อ 1.4 — figure n has layers of n, n + 1, n + 2, n + 3 glasses: 4n + 6, so figure 15 has 66.

The answer is the number of glasses. ``check`` adds the layers."""

PARAMS = {'n': 15, 'layers': 4}
ANSWER = 66
VARIANTS = [{'n': 20}, {'layers': 5}, {'n': 7, 'layers': 3}]


def solve(n=15, layers=4):
    return layers * n + layers * (layers - 1) // 2


def check(n=15, layers=4):
    return sum(n + k for k in range(layers))
