"""ข้อ 18 — With BC = 1: AC = 2 and AE = CE = 2/√3, so ACE has 2 + 4/√3 and ABCD has 2 + 2√3; the ratio is 3 − √3.

``check`` finds E with coordinates; whole is the perimeter of ACE."""
from math import hypot, radians, sqrt, tan

PARAMS = {'whole': 1}
ANSWER = 3 - sqrt(3)
TOL = 1e-9
VARIANTS = [{'whole': 2}]


def solve(whole=1):
    return whole * (3 - sqrt(3))


def check(whole=1):
    b = 1 / tan(radians(30))                                    # AB when BC = 1
    e = 1 / tan(radians(60))
    small = hypot(b, 1) + (b - e) + hypot(e, 1)
    return whole * 2 * (b + 1) / small

