"""ข้อ 8 — 50% of 1,500 = 750 beats 551.25, 300 and 90 (option 1).

The answer is the 1-based option with the largest value; each option is (percent, base). ``check`` compares the options pairwise by cross-multiplication."""

from fractions import Fraction

PARAMS = {'opts': [(50, 1500), (45, 1225), (30, 1000), (15, 600)]}
ANSWER = 1
VARIANTS = [{'opts': [(15, 600), (30, 1000), (50, 1500), (45, 1225)]}, {'opts': [(50, 1500), (65, 1225), (30, 1000), (15, 600)]}, {'opts': [(20, 900), (25, 800), (40, 400), (90, 150)]}]


def solve(opts=[(50, 1500), (45, 1225), (30, 1000), (15, 600)]):
    vals = [Fraction(p * b, 100) for p, b in opts]
    return vals.index(max(vals)) + 1


def check(opts=[(50, 1500), (45, 1225), (30, 1000), (15, 600)]):
    for i, (p, b) in enumerate(opts):
        if all(p * b >= q * c for q, c in opts):
            return i + 1
    return None
