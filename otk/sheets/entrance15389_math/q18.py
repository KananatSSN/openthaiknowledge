"""ข้อ 18 — sin(A + 2B) with sin A = 2/3 and sin B = 1/3: (2/3)(7/9) + (√5/3)(4√2/9).

``check`` evaluates the angles."""
from math import asin, sin, sqrt

PARAMS = {'u': (1, 3)}
ANSWER = (14 + 4 * 10 ** 0.5) / 27
VARIANTS = [{'u': (1, 4)}, {'u': (2, 5)}]


def solve(u=(1, 3)):
    u = u[0] / u[1]
    return 2 * u * (1 - 2 * u * u) + sqrt(1 - 4 * u * u) * 2 * u * sqrt(1 - u * u)


def check(u=(1, 3)):
    u = u[0] / u[1]
    return sin(asin(2 * u) + 2 * asin(u))
