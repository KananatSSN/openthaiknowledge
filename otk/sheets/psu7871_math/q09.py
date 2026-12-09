"""ข้อ 9 — 3x + 2 has variance 27 and mean 17, so x has variance 3 and mean 5; 2x + 1 has variance 12 and mean 11 (option 5).

The answer is (variance, mean) of set 1. ``check`` builds a two-point data set with those statistics."""

from fractions import Fraction

PARAMS = {'s1': (2, 1), 's2': (3, 2), 'var2': 27, 'mean2': 17}
ANSWER = (12, 11)
VARIANTS = [{'var2': 12}, {'mean2': 8}, {'s1': (4, -3)}]


def solve(s1=(2, 1), s2=(3, 2), var2=27, mean2=17):
    vx = Fraction(var2, s2[0] ** 2)
    mx = Fraction(mean2 - s2[1], s2[0])
    out = (s1[0] ** 2 * vx, s1[0] * mx + s1[1])
    return tuple(int(v) if v.denominator == 1 else float(v) for v in out)


def check(s1=(2, 1), s2=(3, 2), var2=27, mean2=17):
    import math
    m = (mean2 - s2[1]) / s2[0]
    sd = math.sqrt(var2) / s2[0]
    xs = [m - sd, m + sd]
    y = [s1[0] * x + s1[1] for x in xs]
    mean = sum(y) / 2
    var = sum((v - mean) ** 2 for v in y) / 2
    return tuple(int(round(v)) if abs(v - round(v)) < 1e-9 else v for v in (var, mean))
