"""ข้อ 10 — per millilitre: A 40/750 ≈ 0.0533, B 115/2160 ≈ 0.0532, C 266/5000 = 0.0532 (C < B < A): option 4.

The answer is the option ordered cheapest first. Each brand is (name, mL a box, packs, boxes a pack, price). ``check`` compares
prices for a common volume."""

from fractions import Fraction

PARAMS = {'milk': (('A', 250, 1, 3, 40), ('B', 180, 3, 4, 115), ('C', 200, 5, 5, 266)), 'opts': ('ABC', 'ACB', 'CAB', 'CBA')}
ANSWER = 4
VARIANTS = [{'milk': (('A', 250, 1, 3, 38), ('B', 180, 3, 4, 115), ('C', 200, 5, 5, 266))}, {'milk': (('A', 250, 1, 3, 40), ('B', 180, 3, 4, 117), ('C', 200, 5, 5, 266))}, {'milk': (('A', 250, 1, 3, 40), ('B', 180, 3, 4, 115), ('C', 200, 5, 5, 280))}]


def solve(milk=(('A', 250, 1, 3, 40), ('B', 180, 3, 4, 115), ('C', 200, 5, 5, 266)), opts=('ABC', 'ACB', 'CAB', 'CBA')):
    rate = {n: Fraction(p, ml * k * b) for n, ml, k, b, p in milk}
    order = "".join(sorted(rate, key=lambda n: rate[n]))
    return opts.index(order) + 1 if order in opts else 0


def check(milk=(('A', 250, 1, 3, 40), ('B', 180, 3, 4, 115), ('C', 200, 5, 5, 266)), opts=('ABC', 'ACB', 'CAB', 'CBA')):
    import math
    vol = math.lcm(*(ml * k * b for _, ml, k, b, _ in milk))
    cost = {n: p * (vol // (ml * k * b)) for n, ml, k, b, p in milk}
    order = "".join(n for n, _ in sorted(cost.items(), key=lambda kv: kv[1]))
    return opts.index(order) + 1 if order in opts else 0
