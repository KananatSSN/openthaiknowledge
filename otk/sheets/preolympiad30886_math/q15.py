"""ข้อ 15 — 27ˣ = (3ˣ)³ = 125.

3ˣ = c and (3ᵏ)ˣ. ``check`` finds x with a logarithm."""
import math

PARAMS = {'c': 5, 'k': 3}
ANSWER = 125
VARIANTS = [{'c': 2}, {'k': 2}, {'c': 7, 'k': 4}]


def solve(c=5, k=3):
    return c ** k


def check(c=5, k=3):
    return (3 ** k) ** math.log(c, 3)
