"""ข้อ 24 — P₉₁ has the area 0.41, z = 1.34 and the height 163.36. For the boys z = −5.7/5 = −1.14: 50 − 37.3 = 12.7%.

``area`` is the 0.41 and ``boys`` the boys' mean. ``solve`` reads the printed table; ``check`` computes the normal curve, which the table rounds."""
import math

PARAMS = {'area': 0.41, 'boys': 169.06}
ANSWER = 12.7
TOL = 0.1
VARIANTS = [{'boys': 169.56}, {'boys': 170.06}, {'area': 0.425, 'boys': 169.46}]
TABLE = {1.14: 0.373, 1.24: 0.392, 1.34: 0.41, 1.44: 0.425}


def solve(area, boys):
    z = next(k for k, v in TABLE.items() if v == area)
    return 100 * (0.5 - TABLE[round((boys - 158 - 4 * z) / 5, 2)])


def check(area, boys):
    under = lambda z: (1 + math.erf(z / math.sqrt(2))) / 2
    lo, hi = 0.0, 5.0
    for _ in range(100):
        z = (lo + hi) / 2
        lo, hi = (z, hi) if under(z) < 0.5 + area else (lo, z)
    return 100 * under((158 + 4 * lo - boys) / 5)
