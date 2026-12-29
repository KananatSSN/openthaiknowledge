"""ข้อ 34 — h(x) = 3 · x/9 = x/3, so h¹⁰⁰(1) = 3⁻¹⁰⁰ and its inverse is 3¹⁰⁰.

``check`` applies h step by step."""
from fractions import Fraction

PARAMS = {'n': 100}
ANSWER = 3 ** 100
VARIANTS = [{'n': 50}]


def solve(n=100):
    return 3 ** n


def check(n=100):
    x = Fraction(1)
    for _ in range(n):
        x = 3 * (x / 9)
    return int(1 / x)
