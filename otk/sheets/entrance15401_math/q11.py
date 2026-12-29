"""ข้อ 11 — (3 + 4i)/5 + (11 − 2i)/5 = (14 + 2i)/5, of absolute value √8.

``check`` takes a square root of the complex number."""
from math import sqrt

PARAMS = {'k': 2}                               # (k + i)/(k − i)
ANSWER = sqrt(2 * sqrt(2))
VARIANTS = [{'k': 3}]


def solve(k=2):
    q = k * k + 1
    x, y = (k * k - 1) / q + 11 / 5, 2 * k / q - 2 / 5
    return (x * x + y * y) ** 0.25


def check(k=2):
    z = ((k + 1j) / (k - 1j) + (3 + 4j) / (1 + 2j)) ** 0.5
    return abs(z)
