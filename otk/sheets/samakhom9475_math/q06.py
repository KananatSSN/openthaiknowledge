"""ข้อ 6 — CA · CB = 0, legs 2√2 and √2, hypotenuse √10: (2), (3), (4) hold, and cos B = 1/√5 is not 1/2.

``check`` measures the triangle; s is the area stated in (3)."""
from math import acos, degrees, dist, sqrt

PARAMS = {'s': 2}
ANSWER = '2, 3, 4'
VARIANTS = [{'s': 4}]


def solve(s=2):
    return '2, 3, 4' if s == 2 else '2, 4'


def check(s=2):
    A, B, C = (0, 1), (3, 2), (2, 3)

    def angle(p, q, r):
        a, b, c = dist(q, r), dist(p, r), dist(p, q)
        return degrees(acos((a * a + c * c - b * b) / (2 * a * c)))
    half = (dist(A, B) + dist(B, C) + dist(C, A)) / 2
    area = sqrt(half * (half - dist(A, B)) * (half - dist(B, C)) * (half - dist(C, A)))
    good = (abs(angle(A, B, C) - 60), abs(angle(A, C, B) - 90), abs(area - s), abs(2 * half - sqrt(2) * (3 + sqrt(5))))
    return ', '.join(k for k, d in zip('1234', good) if d < 1e-6)
