"""ข้อ 14 — tilings of a 1 × n strip by 1 × 1 and 1 × 2 tiles follow the Fibonacci rule: 13 for n = 6.

The answer is the number of patterns. ``check`` lists every sequence of tiles."""

PARAMS = {'n': 6}
ANSWER = 13
VARIANTS = [{'n': 4}, {'n': 8}, {'n': 10}]


def solve(n=6):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def check(n=6):
    from itertools import product
    return sum(1 for k in range(n + 1) for seq in product((1, 2), repeat=k) if sum(seq) == n)
