"""ข้อ 18 — The outer angle at I: 35° + 30° = 65°.

``check`` measures with coordinates; c is the 50."""
from cmath import phase, rect
from math import degrees, radians, sin, tan

PARAMS = {'c': 50}
ANSWER = 65
VARIANTS = [{'c': 70}]


def solve(c=50):
    return (180 - 60 - c) / 2 + 30


def check(c=50):
    # B = 0, C = 1; I lies on the bisectors at B and C
    u, v = radians(30), radians(c / 2)
    x = tan(v) / (tan(u) + tan(v))
    I_ = complex(x, x * tan(u))
    A = rect(sin(radians(c)) / sin(radians(120 - c)), radians(60))
    D = A.real - A.imag * (I_.real - A.real) / (I_.imag - A.imag)
    return round(degrees(abs(phase((D - I_) / (0 - I_)))), 6)

