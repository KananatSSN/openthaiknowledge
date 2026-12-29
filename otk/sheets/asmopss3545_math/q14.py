"""ข้อ 14 — C is 6 above the middle of AB = 12; P and Q are 2 and 3 to its sides, and tan⁻¹(1/3) + tan⁻¹(1/2) = 45°.

``check`` uses the scalar product with the legs as axes."""
from math import acos, atan, degrees, hypot

PARAMS = {'parts': (4, 5, 3)}
ANSWER = 45
VARIANTS = [{'parts': (1, 1, 1)}]


def solve(parts=(4, 5, 3)):
    h = sum(parts) / 2
    return degrees(atan((h - parts[0]) / h) + atan((h - parts[2]) / h))


def check(parts=(4, 5, 3)):
    s = sum(parts)
    p, q = parts[0] / s, (parts[0] + parts[1]) / s
    P, Q = (1 - p, p), (1 - q, q)               # A = (1, 0), B = (0, 1), C the origin
    return degrees(acos((P[0] * Q[0] + P[1] * Q[1]) / hypot(*P) / hypot(*Q)))
