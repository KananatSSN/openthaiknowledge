"""ข้อ 17 — f is the sign of x on R − {0}: D′ = {0} and R = {−1, 1}, so n(D′ × R) = 2.

``check`` tabulates f; shift is added to x² under the root."""
from math import sqrt

PARAMS = {'shift': 0}
ANSWER = 2
VARIANTS = [{'shift': -4}]


def solve(shift=0):
    # x² − 4 in place of x²: the left-out numbers are the interval [−2, 2]
    return 2 if shift == 0 else 'อนันต์'


def check(shift=0):
    out, values = 0, set()
    for k in range(-800, 801):
        x = k / 8
        try:
            values.add(round(x / sqrt(x * x + shift), 9))
        except (ZeroDivisionError, ValueError):
            out += 1
    return out * len(values) if out < 5 and len(values) < 5 else 'อนันต์'
