"""ข้อ 10 — 675 mWh less 20%.

``check`` takes the parts of the whole; s is the 20 percent."""
from fractions import Fraction

PARAMS = {'s': 20}
ANSWER = 540
VARIANTS = [{'s': 40}]


def solve(s=20):
    return 4500 * 15 * (100 - s) // 10 ** 4


def check(s=20):
    sensor = 4500 - 4500 // 2 - 4500 * 3 // 10 - 4500 // 20
    return sensor - Fraction(sensor * s, 100)

