"""ข้อ 43 — AB = (1, 1) turned by 120° has the sum 2 cos 120° = −1; 3 − 1.

``check`` multiplies by the unit complex number."""
from cmath import exp, pi
from math import cos

PARAMS = {'deg': 120}
ANSWER = 2
VARIANTS = [{'deg': 60}, {'deg': 180}]


def solve(deg=120):
    return 3 + 2 * cos(deg * pi / 180)


def check(deg=120):
    c = 3 + ((4 + 1j) - 3) * exp(1j * deg * pi / 180)
    return c.real + c.imag
