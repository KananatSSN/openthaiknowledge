"""ข้อ 62 — ∠ABC = 30 + 25 = 55°, so ∠AOC = 110°; in DAOE, x = 360 − 150 − 110 − 32 = 68°.

``check`` places the circle with a level tangent DE."""
import math

PARAMS = {'bao': 30, 'bco': 25, 'deo': 32}
ANSWER = 68
VARIANTS = [{'bao': 35}, {'deo': 36}, {'bao': 28, 'bco': 30, 'deo': 30}]


def solve(bao=30, bco=25, deo=32):
    return 360 - (180 - bao) - 2 * (bao + bco) - deo


def check(bao=30, bco=25, deo=32):
    c = math.radians(deo)                        # OC points at E, and DE is level above O
    a = c + math.radians(2 * (bao + bco))
    A = (math.cos(a), math.sin(a))
    b = a + math.radians(180 - 2 * bao)          # triangle OAB is isosceles
    B = (math.cos(b), math.sin(b))
    return math.degrees(math.atan2(A[1] - B[1], A[0] - B[0])) % 180 if A[0] > B[0] else 180 - math.degrees(
        math.atan2(A[1] - B[1], A[0] - B[0]))
