"""ข้อ 29 — AC = (6, 2) and BD = (7, 7): cos = 56/(2√10·7√2) = 2/√5, sin = 1/√5.

``check`` uses the slopes 1/3 and 1."""
from math import acos, asin, atan, hypot, pi, sqrt

PARAMS = {'d': (6, 5)}                          # the corner D
ANSWER = '1'
VARIANTS = [{'d': (3, 6)}]
_O = (asin(1 / sqrt(5)), acos(1 / sqrt(5)), pi / 3, pi / 4, pi / 6)


def solve(d=(6, 5)):
    p, q = d[0] + 1, d[1] + 2
    t = acos(abs(6 * p + 2 * q) / (hypot(6, 2) * hypot(p, q)))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o - t) < 1e-9)


def check(d=(6, 5)):
    m, n = 1 / 3, (d[1] + 2) / (d[0] + 1)
    t = atan(abs((n - m) / (1 + m * n)))
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o - t) < 1e-9)
