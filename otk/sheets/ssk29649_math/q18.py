"""ข้อ 1.18 — day n has an n × n rhombus of cells: 14² = 196.

The answer is the cells. ``check`` counts the rhombus."""

PARAMS = {'n': 14}
ANSWER = 196
VARIANTS = [{'n': 10}, {'n': 20}, {'n': 5}]


def solve(n=14):
    return n * n


def check(n=14):
    return sum(1 for i in range(n) for j in range(n))
