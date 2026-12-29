"""ข้อ 8 — x + 5 ≤ (2 + √x)² gives √x ≥ 1/4: A = [1/16, ∞), B = (−3, 7), B − A = (−3, 1/16).

``check`` tests numbers 1/32 apart."""
from math import sqrt

PARAMS = {'k': 2}                               # √(x + 5) − √x ≤ k
ANSWER = '4'
VARIANTS = [{'k': 1}]


def solve(k=2):
    return '4' if ((5 - k * k) / (2 * k)) ** 2 == 1 / 16 else 'ไม่มี'


def check(k=2):
    G = [j / 32 for j in range(-200, 400)]

    def a(x):
        return x >= 0 and sqrt(x + 5) - sqrt(x) <= k + 1e-12

    def b(x):
        return abs(x - 2) < 5
    T = ((lambda x: a(x) or b(x), lambda x: -3 < x < 7), (lambda x: a(x) and b(x), lambda x: -3 < x <= 1 / 16),
         (lambda x: a(x) and not b(x), lambda x: x > 7), (lambda x: b(x) and not a(x), lambda x: -3 < x < 1 / 16))
    return ', '.join(str(i) for i, (f, g) in enumerate(T, 1) if all(f(x) == g(x) for x in G)) or 'ไม่มี'
