"""ข้อ 8 — the second group has 10 people and variance 2050 − 2025 = 25; equal means: (15 · 20 + 10 · 25)/25.

``check`` pools the squares."""
from fractions import Fraction as F

PARAMS = {'n1': 15, 'mean': 45, 'v1': 20, 'sum2': 450, 'sq2': 20500}
ANSWER = 22
VARIANTS = [{'sq2': 20450}, {'v1': 30}]


def solve(n1=15, mean=45, v1=20, sum2=450, sq2=20500):
    n2 = F(sum2, mean)
    return (n1 * v1 + n2 * (sq2 / n2 - mean ** 2)) / (n1 + n2)


def check(n1=15, mean=45, v1=20, sum2=450, sq2=20500):
    n = n1 + sum2 // mean
    return F(n1 * (v1 + mean ** 2) + sq2, n) - F(n1 * mean + sum2, n) ** 2
