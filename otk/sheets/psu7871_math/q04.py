"""ข้อ 4 — 0.2^(−2/3) ≈ 2.92, 0.2^(2/3) ≈ 0.34, 0.3^(3/2) ≈ 0.16, 2^(2/3) ≈ 1.59, 3^(3/2) ≈ 5.20: the median is 2^(2/3) (option 4).

The answer is the option of the median. Each value is (base, exponent) as fractions. ``solve`` sorts floats; ``check`` compares
sixth powers exactly."""

from fractions import Fraction

PARAMS = {'vals': (((1, 5), (-2, 3)), ((1, 5), (2, 3)), ((3, 10), (3, 2)), ((2, 1), (2, 3)), ((3, 1), (3, 2)))}
ANSWER = 4
VARIANTS = [{'vals': (((1, 5), (-2, 3)), ((1, 5), (2, 3)), ((3, 10), (3, 2)), ((5, 1), (1, 2)), ((3, 1), (3, 2)))}, {'vals': (((1, 5), (-2, 3)), ((9, 1), (1, 2)), ((3, 10), (3, 2)), ((2, 1), (2, 3)), ((3, 1), (3, 2)))}, {'vals': (((1, 5), (-2, 3)), ((1, 5), (2, 3)), ((3, 10), (3, 2)), ((2, 1), (2, 3)), ((1, 10), (1, 1)))}]


def solve(vals=(((1, 5), (-2, 3)), ((1, 5), (2, 3)), ((3, 10), (3, 2)), ((2, 1), (2, 3)), ((3, 1), (3, 2)))):
    f = [float(Fraction(*b)) ** (e[0] / e[1]) for b, e in vals]
    order = sorted(range(len(f)), key=lambda i: f[i])
    return order[len(f) // 2] + 1


def check(vals=(((1, 5), (-2, 3)), ((1, 5), (2, 3)), ((3, 10), (3, 2)), ((2, 1), (2, 3)), ((3, 1), (3, 2)))):
    from functools import cmp_to_key
    six = lambda i: Fraction(*vals[i][0]) ** (6 * vals[i][1][0] // vals[i][1][1])
    order = sorted(range(len(vals)), key=cmp_to_key(lambda i, j: (six(i) > six(j)) - (six(i) < six(j))))
    return order[len(vals) // 2] + 1
