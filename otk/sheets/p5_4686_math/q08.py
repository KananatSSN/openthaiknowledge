"""ข้อ 8 — 45%, 0.45 and 9/20 are all 0.45; ร้อยละ 9 is 0.09 (option 2).

Each option is written as a fraction (numerator, denominator): 45% = 45/100, ร้อยละ 9 = 9/100, 0.45 = 45/100, 9/20. The answer is the 1-based option whose value differs from the rest. ``check`` counts, for each option, how many others it equals by cross-multiplication."""

from fractions import Fraction

PARAMS = {'opts': [(45, 100), (9, 100), (45, 100), (9, 20)]}
ANSWER = 2
VARIANTS = [{'opts': [(9, 100), (45, 100), (45, 100), (9, 20)]}, {'opts': [(45, 100), (45, 100), (9, 20), (4, 10)]}, {'opts': [(3, 4), (75, 100), (7, 10), (15, 20)]}]


def solve(opts=[(45, 100), (9, 100), (45, 100), (9, 20)]):
    from collections import Counter
    vals = [Fraction(a, b) for a, b in opts]
    c = Counter(vals)
    odd = [i + 1 for i, v in enumerate(vals) if c[v] == 1]
    return odd[0] if len(odd) == 1 else None


def check(opts=[(45, 100), (9, 100), (45, 100), (9, 20)]):
    for i, (a, b) in enumerate(opts):
        same = sum(1 for j, (c, d) in enumerate(opts) if j != i and a * d == c * b)
        if same == 0:
            return i + 1
    return None
