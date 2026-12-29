"""ข้อ 95 — In OABC two angles are right, so ∠ABC = 115° and x = 180 − 115 = 65°.

``check`` measures the slope of the tangent at C."""
import math

PARAMS = {'aoc': 65}
ANSWER = 65
VARIANTS = [{'aoc': 40}, {'aoc': 75}, {'aoc': 110}]


def solve(aoc=65):
    return 180 - (360 - 90 - 90 - aoc)


def check(aoc=65):
    t = math.radians(aoc - 90)                   # O at the origin, A = (0, −1)
    C = (math.cos(t), math.sin(t))
    b = (1 + C[1] * -1 * -1) if C[0] == 0 else (1 + C[1]) / C[0]     # B = (b, −1) lies on C·P = 1
    return math.degrees(math.atan2(C[1] + 1, C[0] - b))
