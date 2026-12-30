"""ข้อ 18 — With AD = 1 the angles of 30° give AC = 2, AE = CE = 2/√3 and AB = √3; the ratio is (3 + √3)/6.

``check`` uses coordinates; parts is the number of equal angles at A."""
from math import cos, hypot, pi, sqrt, tan

PARAMS = {'parts': 3}
ANSWER = (3 + sqrt(3)) / 6
TOL = 1e-9
VARIANTS = [{'parts': 4}]


def solve(parts=3):
    # E and C lie on the first and the second ray from AD
    t = pi / 2 / parts
    de, dc = tan(t), tan(2 * t)
    return (1 / cos(t) + 1 / cos(2 * t) + dc - de) / (2 + 2 * dc)


def check(parts=3):
    # A(0, 0), D(0, 1); E and C on the line y = 1 from rays turned step by step
    c, s = cos(pi / 2 / parts), sqrt(1 - cos(pi / 2 / parts) ** 2)
    x, y, points = 0.0, 1.0, []
    for _ in range(2):
        x, y = x * c + y * s, -x * s + y * c
        points.append(x / y)
    e, k = points
    return (hypot(e, 1) + hypot(k, 1) + k - e) / (2 * (k + 1))

