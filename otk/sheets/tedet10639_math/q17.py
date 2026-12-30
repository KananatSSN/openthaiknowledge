"""ข้อ 17 — AB = 5: a = 25, b = 5 and c = 4 + 5.

``check`` takes the area from the corners; u is the 4 squares from A to 8."""
from math import isqrt

PARAMS = {'u': 4}
ANSWER = 39
VARIANTS = [{'u': 0}]


def solve(u=4):
    n = u * u + 9
    return n + isqrt(n) + 4 + isqrt(n)


def check(u=4):
    A, B = complex(4, 0), complex(4 + u, 3)
    D = A + (B - A) * 1j
    C = D + B - A
    p = (A, B, C, D)
    area = sum(p[k - 1].real * p[k].imag - p[k].real * p[k - 1].imag for k in range(4)) / 2
    return round(area + abs(B - A) + A.real + abs(B - A), 9)

