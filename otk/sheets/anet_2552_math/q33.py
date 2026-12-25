"""ข้อ 33 — dividing by the product: x = logₐ(c − b) + logₐ(c + b) = logₐ(c² − b²) = logₐ a² = 2.

2 is ``k``, with aᵏ + b² = c². ``check`` puts in a = 3 and b = ½."""
import math

PARAMS = {'k': 2}
ANSWER = 2
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 5}]


def solve(k):
    return k


def check(k):
    a, b = 3, 0.5
    c = math.sqrt(a ** k + b * b)
    p, q = math.log(a) / math.log(c + b), math.log(a) / math.log(c - b)
    return (p + q) / (p * q)
