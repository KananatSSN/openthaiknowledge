"""ข้อ 18 — figure n has n squares below and n − 1 above: 2n − 1, so figure 17 has 33.

The answer is the squares. ``check`` builds the figure."""

PARAMS = {'n': 17}
ANSWER = 33
VARIANTS = [{'n': 10}, {'n': 25}, {'n': 3}]


def solve(n=17):
    return 2 * n - 1


def check(n=17):
    return len({(x, 0) for x in range(n)} | {(x, 1) for x in range(n - 1)})
