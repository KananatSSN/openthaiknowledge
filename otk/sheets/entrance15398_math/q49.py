"""ข้อ 49 — Ten marks of 100 do not vary. 1 is another province, V = 0.2 and 0.7 in 3, and standard marks must add to 0.

``check`` computes each claim."""
from math import sqrt

PARAMS = {'v': 100}                             # the variance of the first set in statement 3
ANSWER = '2'
VARIANTS = [{'v': 1600}]


def solve(v=100):
    return '2, 3' if sqrt(v) / 50 > 7 / 10 else '2'


def check(v=100):
    one = {'นนทบุรี'} == {'ปทุมธานี'}             # the line speaks for the province it was drawn from
    x = [100] * 10
    m = sum(x) / 10
    two = m == 100 and sum((a - m) ** 2 for a in x) == 0
    a, b = [50 - sqrt(v), 50 + sqrt(v)], [10 - 7, 10 + 7]

    def spread(d):                              # the standard deviation as a part of the mean
        u = sum(d) / 2
        return sqrt(sum((t - u) ** 2 for t in d) / 2) / u
    return ', '.join(str(i) for i, t in enumerate((one, two, spread(a) > spread(b), sum((-2, -1, 0, 1, 2, 3)) == 0), 1) if t)
