"""ข้อ 25 — z = −1.5 and 2.5: 0.4332 + 0.4938 = 0.9270, so 9270 people.

``lo`` and ``hi`` are the 49 and 73. ``solve`` reads the printed table; ``check`` computes the normal curve."""
import math

PARAMS = {'lo': 49, 'hi': 73}
ANSWER = 9270
TOL = 2
VARIANTS = [{'lo': 58}, {'hi': 67}, {'lo': 43}]
TABLE = {0: 0, 1.5: 0.4332, 2.5: 0.4938}


def solve(lo, hi):
    area = lambda x: math.copysign(TABLE[abs(x - 58) / 6], x - 58)
    return 10000 * (area(hi) - area(lo))


def check(lo, hi):
    under = lambda x: math.erf((x - 58) / 6 / math.sqrt(2)) / 2
    return 10000 * (under(hi) - under(lo))
