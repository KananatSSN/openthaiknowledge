"""ข้อ 11 — Two sharp ends, two bulges and a waist. The answer is the option number.

``check`` walks along the axis and records how the radius changes; b is the width of a rectangle of height 5 with a turned axis."""
from fractions import Fraction

PARAMS = {'b': 4}
ANSWER = 5
VARIANTS = [{'b': 5}]


def solve(b=4):
    # the heights of the two other corners meet the diagonal at one point only in a square
    feet = {Fraction(b * b, b * b + 25), Fraction(25, b * b + 25)}
    return 5 if len(feet) == 2 else 1


def check(b=4):
    # (ends, bulges, waists) of the five options
    o = (('sharp', 'sharp', 1, 0), ('flat', 'flat', 0, 1), ('flat', 'sharp', 1, 1), ('sharp', 'sharp', 0, 0), ('sharp', 'sharp', 2, 1))
    u = Fraction(b * b, b * b + 25)              # the foot of one corner on the diagonal of length 1
    tent = lambda x, foot: x / foot if x <= foot else (1 - x) / (1 - foot)
    r = [max(tent(Fraction(k, 820), u), tent(Fraction(k, 820), 1 - u)) for k in range(821)]
    steps = [0 if x == y else (1 if y > x else -1) for x, y in zip(r, r[1:])]
    shape = [steps[0]]
    for s in steps:
        if s != shape[-1]:
            shape.append(s)
    if 0 in shape:
        shape = [s for s in shape if s]
    bulges = sum(a > c for a, c in zip(shape, shape[1:]))
    waists = sum(a < c for a, c in zip(shape, shape[1:]))
    ends = tuple('flat' if e else 'sharp' for e in (r[0], r[-1]))
    return o.index((*ends, bulges, waists)) + 1

