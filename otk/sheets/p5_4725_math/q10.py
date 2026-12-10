"""ข้อ 10 — 0.025 km, 2,500 cm and 25,000 mm are all 25 m; 250 m is the odd one (option 2).

Each option is (amount, millimetres per unit). The answer is the 1-based option whose length differs from the rest. ``check`` counts, for each option, how many others equal it in millimetres."""

from fractions import Fraction

PARAMS = {'opts': [(0.025, 1000000), (250, 1000), (2500, 10), (25000, 1)]}
ANSWER = 2
VARIANTS = [{'opts': [(250, 1000), (0.025, 1000000), (2500, 10), (25000, 1)]}, {'opts': [(0.025, 1000000), (25, 1000), (2500, 10), (2500, 1)]}, {'opts': [(0.4, 1000000), (400, 1000), (40000, 10), (40, 1000)]}]


def solve(opts=[(0.025, 1000000), (250, 1000), (2500, 10), (25000, 1)]):
    from collections import Counter
    v = [Fraction(str(a)) * f for a, f in opts]
    c = Counter(v)
    odd = [i + 1 for i, x in enumerate(v) if c[x] == 1]
    return odd[0] if len(odd) == 1 else None


def check(opts=[(0.025, 1000000), (250, 1000), (2500, 10), (25000, 1)]):
    mm = [round(a * f) for a, f in opts]
    for i, x in enumerate(mm):
        if sum(1 for j, y in enumerate(mm) if j != i and y == x) == 0:
            return i + 1
    return None
