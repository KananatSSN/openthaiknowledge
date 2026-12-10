"""ข้อ 17 — cost 18000/1.2 = 15000; 90% of 18000 is 16200: profit 1200, 8% (option 1).

The answer is the option. ``opts`` are (baht, percent). ``check`` searches the cost."""

from fractions import Fraction

PARAMS = {'tag': 18000, 'markup': 20, 'off': 10, 'opts': ((1200, 8), (1200, 7), (1800, 12), (1800, 10))}
ANSWER = 1
VARIANTS = [{'off': 5, 'opts': ((2100, 14), (1200, 7), (1800, 12), (1800, 10))}, {'markup': 25, 'opts': ((1200, 8), (1800, 12), (1800, 10), (1800, 13))}, {'tag': 24000, 'opts': ((1200, 8), (1600, 8), (1800, 12), (1800, 10))}]


def solve(tag=18000, markup=20, off=10, opts=((1200, 8), (1200, 7), (1800, 12), (1800, 10))):
    cost = Fraction(tag * 100, 100 + markup)
    prof = Fraction(tag * (100 - off), 100) - cost
    pick = (prof, prof * 100 / cost)
    hit = [i + 1 for i, o in enumerate(opts) if (Fraction(o[0]), Fraction(o[1])) == pick]
    return hit[0] if len(hit) == 1 else None


def check(tag=18000, markup=20, off=10, opts=((1200, 8), (1200, 7), (1800, 12), (1800, 10))):
    cost = next(c for c in range(1, tag) if c * (100 + markup) == tag * 100)
    sell = tag - tag * off / 100
    prof = sell - cost
    hit = [i + 1 for i, o in enumerate(opts) if abs(o[0] - prof) < 1e-9 and abs(o[1] - 100 * prof / cost) < 1e-9]
    return hit[0] if len(hit) == 1 else None
