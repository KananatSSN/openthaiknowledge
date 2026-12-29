"""ข้อ 44 — The mean would be 3500. Then the joint variance would be at least 500², not 5², so nothing fits.
(5.83 = √34 comes from averaging the variances as if the means were equal.)

``check`` works out the joint standard deviation for each option."""
from math import sqrt

PARAMS = {'joint': 5}                           # the joint standard deviation
ANSWER = '5'
VARIANTS = [{'joint': sqrt((16 + 5.83 ** 2) / 2 + 500 ** 2)}]
_O = ((2750, 4.5), (3500, 5.83), (3600, 1), (3700, 4.5))


def solve(joint=5):
    mean = 2 * 3000 - 2500
    var = 2 * (joint ** 2 - (mean - 3000) ** 2) - 16
    return ', '.join(str(i) for i, (m, s) in enumerate(_O, 1) if m == mean and var > 0 and abs(sqrt(var) - s) < 0.005) or '5'


def check(joint=5):
    ok = []
    for i, (m, s) in enumerate(_O, 1):
        x = [2500 - 4, 2500 + 4, m - s, m + s]
        c = sum(x) / 4
        if abs(c - 3000) < 1e-9 and abs(sqrt(sum((v - c) ** 2 for v in x) / 4) - joint) < 0.005:
            ok.append(str(i))
    return ', '.join(ok) or '5'
