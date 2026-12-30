"""ข้อ 5 — ∠FBE = 42°, so ∠ABC = 84°, ∠BAD = 96° and ∠AEC = 180° − 48°.

``check`` measures with coordinates; f is the 138."""
from cmath import phase, rect
from math import degrees, radians, sin, tan

PARAMS = {'f': 138}
ANSWER = 132
VARIANTS = [{'f': 130}]


def solve(f=138):
    return 180 - (180 - 2 * (180 - f)) / 2


def check(f=138):
    # B = 0, C on the x axis; look for the angle B whose bisector meets AD under f
    for b in range(1, 180):
        A = rect(2, radians(b))
        F = A.imag / tan(radians(b / 2)) + 1j * A.imag
        if abs(degrees(abs(phase((0 - F) / 1))) - f) < 1e-6:
            E = A + rect(1, radians(-(180 - b) / 2)) * A.imag / sin(radians((180 - b) / 2))
            return round(degrees(abs(phase((A - E) / 1))), 6)
    return None

