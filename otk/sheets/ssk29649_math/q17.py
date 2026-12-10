"""ข้อ 1.17 — figure n has rows of 1, 2, …, n + 1 dots: (n + 1)(n + 2)/2, so figure 29 has 465.

The answer is the dots. ``check`` adds rows."""

PARAMS = {'n': 29}
ANSWER = 465
VARIANTS = [{'n': 10}, {'n': 50}, {'n': 4}]


def solve(n=29):
    return (n + 1) * (n + 2) // 2


def check(n=29):
    return sum(range(1, n + 2))
