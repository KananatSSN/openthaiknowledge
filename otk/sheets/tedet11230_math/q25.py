"""ข้อ 25 — The draw was 2 : 2, so Thailand scored 6 of the 8.

``check`` tries all results; g is the 8 goals against India."""
from fractions import Fraction
from itertools import product

PARAMS = {'g': 8}
ANSWER = 6
VARIANTS = [{'g': 9}]


def solve(g=8):
    # Thailand let in 4 − x goals by Malaysia and 2 − x by India, where x : x was the draw
    x = Fraction(4 + 2 - 2, 2)
    return g - x


def check(g=8):
    out = []
    for tm, ti, mt, mi, it in product(range(10), range(10), range(5), range(5), range(3)):
        im = mi                                  # the draw
        if mt + it == 2 and mt + mi == 4 and tm + im == 5 and im + it == 2 and ti + mi == g and tm > mt and ti > it:
            out.append(ti)
    return out[0] if len(out) == 1 else None

