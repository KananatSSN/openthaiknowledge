"""ข้อ 9 — ∠ABC = 90° splits into the angles AB and CB make with the parallels: x + y = 90 with x : y = 1 : 4, so y = 72°; the
diagonal BD is 45° below BA, meeting l1 at 72 − 45 = 27°.

The answer is ∠AEB. ``check`` builds the square in coordinates."""

from fractions import Fraction

PARAMS = {'ratio': (1, 4)}
ANSWER = 27
VARIANTS = [{'ratio': (1, 2)}, {'ratio': (1, 5)}, {'ratio': (2, 3)}]


def solve(ratio=(1, 4)):
    y = Fraction(90 * ratio[1], sum(ratio))
    v = y - 45 if y > 45 else 45 - y
    return int(v) if v.denominator == 1 else float(v)


def check(ratio=(1, 4)):
    import math
    x = 90 * ratio[0] / sum(ratio)
    y = 90 - x
    B = (0.0, 0.0)
    A = (math.cos(math.radians(y)), math.sin(math.radians(y)))
    C = (math.cos(math.radians(-x)), math.sin(math.radians(-x)))
    D = (A[0] + C[0], A[1] + C[1])
    # E: where line BD meets the horizontal line through A
    t = A[1] / D[1]
    Ep = (t * D[0], t * D[1])
    u, w = (B[0] - Ep[0], B[1] - Ep[1]), (A[0] - Ep[0], A[1] - Ep[1])
    v = math.degrees(math.acos(abs(u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
