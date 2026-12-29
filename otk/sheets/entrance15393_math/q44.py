"""ข้อ 44 — log₂ a = 2 and log₂ b = 0: a = 4, b = 1, √(16 + 0) = 4.

``check`` searches for the two logarithms."""
from math import log, sqrt

PARAMS = {'p': 4, 'q': 6}
ANSWER = 4
VARIANTS = [{'p': 1, 'q': 2}]


def solve(p=4, q=6):
    a, b = 3 * q - 4 * p, 2 * q - 3 * p         # log₂ a and log₂ b
    return sqrt(2 ** (a * 2 * 2 ** b) + b / (1 + a))


def check(p=4, q=6):
    u, v = next((u, v) for u in range(-20, 21) for v in range(-20, 21) if 2 * u - 3 * v == p and 3 * u - 4 * v == q)
    a, b = 2.0 ** u, 2.0 ** v
    return sqrt(a ** (2 * b) + log(b) / log(2 * a))
