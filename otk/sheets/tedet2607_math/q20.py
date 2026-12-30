"""ข้อ 20 — AD = 12, CD = 9 and AC = 15.

``check`` uses similar triangles; b is the 16."""
from math import sqrt

PARAMS = {'b': 16}
ANSWER = 24
TOL = 1e-09
VARIANTS = [{'b': 10}]


def solve(b=16):
    h2 = 400 - b * b
    cd = h2 / b
    return cd + sqrt(h2 + cd * cd)


def check(b=16):
    bc = 400 / b                    # BD : AB = AB : BC
    return bc - b + sqrt(bc * bc - 400)

