"""ข้อ 26 — f(4) = 5 and (x − 4)/(√x − 2) = √x + 2 → 4, so 4 − 16k = 20.

``check`` takes values close to 4 and solves for k."""
from math import sqrt

PARAMS = {'up': 1}
ANSWER = -1
TOL = 1e-6
VARIANTS = [{'up': 2}, {'up': -4}]


def solve(up=1):
    return (4 - (4 + up) * 4) / 16


def check(up=1):
    h = 1e-6
    near = [(4 + up) * (x - 4) / (sqrt(x) - 2) for x in (4 - h, 4 + h)]
    return (4 - sum(near) / 2) / 4 ** 2
