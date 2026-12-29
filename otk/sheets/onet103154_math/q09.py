"""ข้อ 9 — Angle ABX = 90° − A = C = 41°, so AX = BX tan 41° = 0.869, a value of table C.

The answer names the tables that hold the value. ``check`` puts the triangle on axes with X at the origin."""
import math

TABLES = {'A': (0.643, 0.656, 0.669), 'B': (0.766, 0.755, 0.743), 'C': (0.839, 0.869, 0.900)}
PARAMS = {'angle': 41, 'height': 1}
ANSWER = 'C'
VARIANTS = [{'angle': 42}, {'height': 2}]


def named(length):
    return ', '.join(t for t, row in TABLES.items() if any(abs(length - v) < 6e-4 for v in row)) or 'ไม่มี'


def solve(angle=41, height=1):
    return named(height * math.tan(math.radians(angle)))


def check(angle=41, height=1):
    xc = height / math.tan(math.radians(angle))      # B is (0, height), C is (xc, 0)
    return named(height * height / xc)               # BA ⟂ BC gives AX · XC = BX²
