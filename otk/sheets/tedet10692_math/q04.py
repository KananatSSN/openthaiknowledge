"""ข้อ 4 — 1/a is larger than 1 and its square larger still. The answer is the option number.

``check`` puts several numbers for a; o lists the options as (sign, power)."""
from fractions import Fraction

PARAMS = {'o': ((1, 1), (-1, 2), (1, -1), (-1, -1), (1, -2))}
ANSWER = 5
VARIANTS = [{'o': ((1, 1), (1, -2), (1, -1), (-1, -1), (-1, 2))}]


def solve(o=((1, 1), (-1, 2), (1, -1), (-1, -1), (1, -2))):
    # with a positive sign the smallest power is the largest value
    return min((p, k) for k, (s, p) in enumerate(o, 1) if s > 0)[1]


def check(o=((1, 1), (-1, 2), (1, -1), (-1, -1), (1, -2))):
    best = set()
    for a in (Fraction(1, 9), Fraction(1, 2), Fraction(8, 9)):
        v = [s * a ** p for s, p in o]
        best.add(v.index(max(v)) + 1)
    return best.pop() if len(best) == 1 else None

