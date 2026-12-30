"""ข้อ 23 — Car A runs 18 km on a litre and needs 11 litres.

``check`` compares the fuel of both cars; w is the distance."""
from fractions import Fraction

PARAMS = {'w': 198}
ANSWER = 374
VARIANTS = [{'w': 216}]


def solve(w=198):
    best = max(Fraction(1962, 109), Fraction(3978, 234))
    return w / best * 34


def check(w=198):
    need = min(Fraction(w * 109, 1962), Fraction(w * 234, 3978))
    return 34 * need

