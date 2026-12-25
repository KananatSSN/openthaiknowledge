"""ข้อ 7 — C = 15° and ∠EAC = 45°, so ∠AEC = 120°. EC = AC sin 45°/sin 120° and BC = AC sin 135°/sin 30°: the quotient is 1/√3.

The figure shows D and E on BC in the order B, D, E, C. ``B`` and ``A`` are the angles. ``check`` uses coordinates."""
import math

PARAMS = {'B': 30, 'A': 135}
ANSWER = 1 / math.sqrt(3)
VARIANTS = [{'A': 90}, {'A': 90, 'B': 45}, {'A': 120}]


def solve(B, A):
    s = lambda t: math.sin(math.radians(t))
    C = 180 - A - B
    return s(A / 3) / s(180 - A / 3 - C) * s(B) / s(A)


def check(B, A):
    b, c = math.tan(math.radians(B)), math.tan(math.radians(180 - A - B))
    x = c / (b + c)                                       # B = (0, 0), C = (1, 0)
    y = b * x
    turn = math.atan2(-y, 1 - x) - math.radians(A / 3)    # from AC towards AB
    return 1 - (x - y * math.cos(turn) / math.sin(turn))
