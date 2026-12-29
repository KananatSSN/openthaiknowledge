"""ข้อ 33 — P(√3/2, 3/2) and PQ = (√3/2, −1/2), so RQ = (√3/2, 1) and the product is 3/4 − 1/2.

``check`` splits RQ into RP + PQ."""
from math import cos, pi, sin, sqrt

PARAMS = {'q': 1}                               # the length of PQ
ANSWER = 0.25
VARIANTS = [{'q': 2}]


def solve(q=1):
    return q * q - 3 * q / 4


def check(q=1):
    px, py = sqrt(3) * cos(pi / 3), sqrt(3) * sin(pi / 3)
    qx, qy = px + q * cos(-pi / 6), py + q * sin(-pi / 6)
    return (qx - px) * (qx - px) + (qy - py) * qy
