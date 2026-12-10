"""ข้อ 1.30 — the same door in (1/2) and different doors out (1/2): 1/4.

The answer is the probability. ``doors`` is the number of doors. ``check`` lists every choice."""

from fractions import Fraction

PARAMS = {'doors': 2}
ANSWER = 0.25
VARIANTS = [{'doors': 3}, {'doors': 4}, {'doors': 5}]
TOL = 1e-12


def solve(doors=2):
    return float(Fraction(1, doors) * Fraction(doors - 1, doors))


def check(doors=2):
    from itertools import product
    tot = good = 0
    for a_in, b_in, a_out, b_out in product(range(doors), repeat=4):
        tot += 1
        good += a_in == b_in and a_out != b_out
    return good / tot
