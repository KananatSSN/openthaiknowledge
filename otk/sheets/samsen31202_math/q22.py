"""ข้อ 22 — 0.05 × 0.75 × 3 m³ takes 20 kg, so 3 × 14 × 0.09 = 3.78 m³ takes 672 kg: 11 bags of 65 kg.

The answer is the bags. Sizes are in centimetres. ``check`` works in litres."""

from fractions import Fraction

PARAMS = {'slab': (5, 75, 300), 'kg': 20, 'walk': (300, 1400, 9), 'bag': 65}
ANSWER = 11
VARIANTS = [{'bag': 50}, {'walk': (300, 1400, 5)}, {'kg': 25}]


def solve(slab=(5, 75, 300), kg=20, walk=(300, 1400, 9), bag=65):
    import math
    per = Fraction(kg, slab[0] * slab[1] * slab[2])
    need = per * walk[0] * walk[1] * walk[2]
    return math.ceil(need / bag)


def check(slab=(5, 75, 300), kg=20, walk=(300, 1400, 9), bag=65):
    v1 = slab[0] * slab[1] * slab[2] / 1000
    v2 = walk[0] * walk[1] * walk[2] / 1000
    need = kg * v2 / v1
    n = 0
    while n * bag < need - 1e-9:
        n += 1
    return n
