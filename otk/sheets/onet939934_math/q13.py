"""ข้อ 13 — The angle at B is 90°, so AC = 10√3/sin 60° = 20 and r = 10.

``check`` finds AB first and uses Pythagoras."""
from math import radians, sin, sqrt, tan

PARAMS = {'A': 60}
ANSWER = 10
VARIANTS = [{'A': 30}]


def solve(A=60):
    return 10 * sqrt(3) / sin(radians(A)) / 2


def check(A=60):
    bc = 10 * sqrt(3)
    ab = bc / tan(radians(A))
    return sqrt(ab * ab + bc * bc) / 2
