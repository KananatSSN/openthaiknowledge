"""ข้อ 57 — cos² + sin² adds to 180, the cosines to −1 and the logarithms cancel in pairs: 179.

``check`` adds everything; the variant stops the first two sums at 90°."""
from math import cos, log, pi, sin, tan

PARAMS = {'n': 180}
ANSWER = 179
VARIANTS = [{'n': 90}]


def solve(n=180):
    r = pi / 180
    return n + sin((n + 0.5) * r) / (2 * sin(0.5 * r)) - 0.5


def check(n=180):
    r = pi / 180
    first = sum(cos(x * r) * (cos(x * r) + 1) for x in range(1, n + 1))
    second = sum(sin(y * r) ** 2 for y in range(1, n + 1))
    return first + second + sum(log(tan(z * r)) / log(2) for z in range(1, 90))
