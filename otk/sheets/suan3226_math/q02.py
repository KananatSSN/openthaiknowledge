"""ข้อ 2 — 0.760, 0.759, 0.75 and 5/7 ≈ 0.714: 5/7 is smallest (option 4).

The answer is the option. ``check`` compares floats."""

from fractions import Fraction

PARAMS = {'opts': ((760, 1000), (759, 1000), (3, 4), (5, 7))}
ANSWER = 4
VARIANTS = [{'opts': ((760, 1000), (3, 4), (5, 7), (2, 3))}, {'opts': ((1, 2), (3, 7))}, {'opts': ((6, 7), (8, 9), (9, 10))}]


def solve(opts=((760, 1000), (759, 1000), (3, 4), (5, 7))):
    vals = [Fraction(*o) for o in opts]
    return vals.index(min(vals)) + 1


def check(opts=((760, 1000), (759, 1000), (3, 4), (5, 7))):
    vals = [a / b for a, b in opts]
    return min(range(len(vals)), key=lambda i: vals[i]) + 1
