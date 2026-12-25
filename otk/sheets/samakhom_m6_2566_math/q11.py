"""ข้อ 11 — the numbers go round in fives: 1, 2, 3, 2, 1; 2023 leaves 3, so the answer is 2.

``first`` holds x₀ and x₁ and ``n`` is the 2023. ``check`` works all of them out."""
from fractions import Fraction

PARAMS = {'first': (1, 2), 'n': 2023}
ANSWER = 2
VARIANTS = [{'n': 2022}, {'first': (3, 5), 'n': 99}, {'first': (2, 7), 'n': 1000}]


def solve(first, n):
    a, b = map(Fraction, first)
    return (a, b, (1 + b) / a, (1 + a + b) / (a * b), (1 + a) / b)[n % 5]


def check(first, n):
    a, b = map(Fraction, first)
    for _ in range(n):
        a, b = b, (1 + b) / a
    return a
