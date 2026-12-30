"""ข้อ 24 — The triangle has angles 70°, 40° and 70°.

``check`` turns the triangle with coordinates; t is the turn."""
from cmath import exp, phase
from math import cos, degrees, radians

PARAMS = {'t': 30}
ANSWER = 70
VARIANTS = [{'t': 20}]


def solve(t=30):
    return 180 - 70 - (70 - t)


def check(t=30):
    # complex numbers with A at 0 and the base to the left; t degrees clockwise
    turn = exp(-1j * radians(t))
    base, top = -1, exp(1j * radians(110)) / (2 * cos(radians(70)))
    base, tip = base * turn, top * turn
    # where the turned left side meets the old right side 0–top
    way = tip - base
    k = -(base / top).imag / (way / top).imag
    meet = base + k * way
    return round(abs(degrees(phase((base - meet) / (0 - meet)))), 6)

