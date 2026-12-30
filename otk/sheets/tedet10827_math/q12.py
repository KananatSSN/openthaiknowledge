"""ข้อ 12 — ∠ACD = ∠ACB = 35°.

``check`` folds with coordinates; a is the 55°."""
from cmath import phase
from math import degrees, radians, tan

PARAMS = {'a': 55}
ANSWER = 20
TOL = 1e-06
VARIANTS = [{'a': 60}]


def solve(a=55):
    return 90 - 2 * (90 - a)


def check(a=55):
    # C = 0, D = i, E = −1 (to the left); A lies on the upper side
    A = 1j - 1 / tan(radians(a))
    u = A / abs(A)
    B = u * u * (1j).conjugate()                 # the mirror image of D in AC
    return round(degrees(abs(phase(B / -1))), 6)

