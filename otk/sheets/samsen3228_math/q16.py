"""ข้อ 16 — the triangular numbers: figure 20 has 20·21/2 = 210 dots.

The answer is the dots. ``check`` adds the rows."""

PARAMS = {'n': 20}
ANSWER = 210
VARIANTS = [{'n': 10}, {'n': 30}, {'n': 7}]


def solve(n=20):
    return n * (n + 1) // 2


def check(n=20):
    return sum(range(1, n + 1))
