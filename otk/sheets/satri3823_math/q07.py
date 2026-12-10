"""ข้อ 7 — figure n has rows of 2, 3, …, n + 1 dots: (n + 1)(n + 2)/2, so figure 59 has 1830.

The answer is the dots. ``check`` adds the rows."""

PARAMS = {'n': 59}
ANSWER = 1830
VARIANTS = [{'n': 10}, {'n': 4}, {'n': 100}]


def solve(n=59):
    return (n + 1) * (n + 2) // 2


def check(n=59):
    return 1 + sum(range(2, n + 2))
