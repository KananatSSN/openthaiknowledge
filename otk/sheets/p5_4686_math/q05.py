"""ข้อ 5 — 45% of 220 = 99 is the largest of 99, 19, 42 and 94 (option 1).

The answer is the 1-based option with the largest value; each option is (percent, base). ``check`` compares the options pairwise by cross-multiplication."""

from fractions import Fraction

PARAMS = {'opts': [(45, 220), (20, 95), (35, 120), (50, 188)]}
ANSWER = 1
VARIANTS = [{'opts': [(50, 188), (45, 220), (20, 95), (35, 120)]}, {'opts': [(45, 220), (20, 95), (35, 120), (60, 188)]}, {'opts': [(10, 900), (25, 300), (80, 100), (5, 1000)]}]


def solve(opts=[(45, 220), (20, 95), (35, 120), (50, 188)]):
    vals = [Fraction(p * b, 100) for p, b in opts]
    return vals.index(max(vals)) + 1


def check(opts=[(45, 220), (20, 95), (35, 120), (50, 188)]):
    for i, (p, b) in enumerate(opts):
        if all(p * b >= q * c for q, c in opts):
            return i + 1
    return None
