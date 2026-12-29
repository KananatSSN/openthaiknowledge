"""ข้อ 48 — The line gives the mean height of the children for a father's height. It is not to be turned round (that needs its own line), nor used for one child or for both parents.

``check`` finds both lines for a set of families: they agree only when all points are on one line."""
from fractions import Fraction as F

PARAMS = {'exact': False}                       # every family lies on the line
ANSWER = '2'
VARIANTS = [{'exact': True}]


def solve(exact=False):
    return '1, 2, 3, 4' if exact else '2'


def check(exact=False):
    X = (160, 165, 170, 175, 180)
    off = (0, 0, 0, 0, 0) if exact else (2, -3, 0, 1, 0)
    k = F(21, 20)
    Y = [k * x + 3 + d for x, d in zip(X, off)]

    def line(u, v):
        m, n = F(sum(u), 5), F(sum(v), 5)
        s = sum((a - m) * (b - n) for a, b in zip(u, v)) / sum((a - m) ** 2 for a in u)
        return s, n - s * m
    turned = line(Y, X) == (1 / k, -3 / k)      # x = (y − 3)/1.05
    each = all(y == k * x + 3 for x, y in zip(X, Y))
    s, c = line(X, Y)
    mean_rule = s * 170 + c == F(sum(Y), 5)     # the line passes through the means
    return ', '.join(str(i) for i, v in enumerate((turned, mean_rule, each, turned, False), 1) if v)
