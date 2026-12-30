"""ข้อ 9 — CA = CA′ gives ∠A = 75°, so ∠ACB = 55° and x = 25°.

``check`` turns the triangle with coordinates; b is the 50."""
from cmath import rect
from math import radians, sin

PARAMS = {'b': 50}
ANSWER = 25
VARIANTS = [{'b': 60}]


def solve(b=50):
    return 180 - b - 75 - 30


def check(b=50):
    def on_line(c):                          # C = 0, B = -1, A over it
        a = 180 - b - c
        A = rect(sin(radians(b)) / sin(radians(a)), radians(180 - c))
        turn = rect(1, radians(-30))
        B1, A1 = -turn, A * turn
        return abs(((A - B1).conjugate() * (A1 - B1)).imag) < 1e-9
    c = next(c for c in range(31, 180 - b) if on_line(c))
    return c - 30

