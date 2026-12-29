"""ข้อ 38 — 99 + 45k ≤ 1500 for k = 0, …, 31.

``check`` counts the visitors."""
PARAMS = {'n': 1500}
ANSWER = 32
VARIANTS = [{'n': 1000}]


def solve(n=1500):
    return (n - 99) // 45 + 1


def check(n=1500):
    return sum(v >= 99 and v % 45 == 99 % 45 for v in range(1, n + 1))
