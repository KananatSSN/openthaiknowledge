"""ข้อ 15 — The differences are 1, 2, 3, …, so a₅₀ = 1 + 49·50/2 = 1,226.

``check`` writes the terms."""

PARAMS = {'n': 50, 'first': 1}
ANSWER = 1226
VARIANTS = [{'n': 100}, {'first': 5}, {'n': 20, 'first': 3}]


def solve(n=50, first=1):
    return first + n * (n - 1) // 2


def check(n=50, first=1):
    a = first
    for step in range(1, n):
        a += step
    return a
