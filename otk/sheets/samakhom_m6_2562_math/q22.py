"""ข้อ 22 — half the sum of 2·(…)¹⁵/n over middle points goes to ½∫₀² x¹⁵ dx = 2¹⁵/16 = 2048.

``e`` is the 15. ``check`` adds up for two large n and takes the error out."""
from fractions import Fraction

PARAMS = {'e': 15}
ANSWER = 2048
TOL = 1e-3
VARIANTS = [{'e': 1}, {'e': 2}, {'e': 6}]


def solve(e):
    return Fraction(2 ** e, e + 1)


def check(e):
    value = lambda n: sum(k ** e for k in range(1, 2 * n, 2)) / n ** (e + 1)
    return (4 * value(1000) - value(500)) / 3
