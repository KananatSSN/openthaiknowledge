"""ข้อ 4 — z = 52° is an outer angle and equals x + y, so the sum is 104°.

``check`` measures with coordinates; d is the 38."""
from cmath import phase
from math import degrees, radians, tan

PARAMS = {'d': 38}
ANSWER = 104
VARIANTS = [{'d': 40}]


def solve(d=38):
    return 2 * (90 - d)


def check(d=38):
    C, D = 0j, 1j                            # the right angle at C
    m = tan(radians(d)) + 0j                 # half of CA
    A, B = 2 * m, 2 * m - D

    def angle(p, v, r):
        return degrees(abs(phase((p - v) / (r - v))))
    return round(angle(A, D, B) + angle(A, C, B) + angle(C, m, D), 6)

