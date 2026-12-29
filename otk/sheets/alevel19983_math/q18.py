"""ข้อ 18 — Fewer than 2 empty boxes means none or one: (0.98)¹⁰ + 10(0.98)⁹(0.02).

``check`` adds one box at a time."""
from math import comb

PARAMS = {'n': 10, 'p': 0.02, 'under': 2}
ANSWER = 0.98 ** 10 + 10 * 0.98 ** 9 * 0.02
VARIANTS = [{'n': 15}, {'p': 0.05}, {'under': 3}]


def solve(n=10, p=0.02, under=2):
    return sum(comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(under))


def check(n=10, p=0.02, under=2):
    dist = [1.0]
    for _ in range(n):
        dist = [a * (1 - p) + b * p for a, b in zip(dist + [0], [0] + dist)]
    return sum(dist[:under])
