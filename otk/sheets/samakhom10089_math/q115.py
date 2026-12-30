"""ข้อ 115 — f = (1 − cos x)/(2 + cos x) = 3/(2 + cos x) − 1 with cos x in [−1/2, 1]: the range is [0, 1].

``check`` samples the printed fraction; end is the right end of the interval."""
from math import cos, pi, sin

PARAMS = {'end': 2 * 3.141592653589793 / 3}
ANSWER = 1
VARIANTS = [{'end': 3.141592653589793 / 2}]


def solve(end=2 * pi / 3):
    return 3 / (2 + cos(end)) - 1


def check(end=2 * pi / 3):
    n = 5000
    values = []
    for k in range(-n, n + 1):
        x = k * end / n if k > 0 else k * (pi / 2) / n
        values.append(sin(x) ** 2 / (cos(x) ** 2 + 3 * cos(x) + 2))
    return max(values) - min(values)
