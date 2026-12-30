"""ข้อ 5 — The angle over one side is 180°/11, and 180 + 11 = 191 is prime.

``check`` measures the angle with coordinates; n is the 11."""
from fractions import Fraction
from math import acos, cos, degrees, gcd, hypot, pi, sin

PARAMS = {'n': 11}
ANSWER = 'E'
VARIANTS = [{'n': 7}]


def solve(n=11):
    g = gcd(180, n)
    s = (180 + n) // g
    return ', '.join(k for k, ok in zip('ABCDE', (s % 3 == 0, s % 7 == 0, s % 11 == 0, s % 13 == 0, all(s % d for d in range(2, s)))) if ok) or 'ไม่มี'


def check(n=11):
    A, B, F = ((cos(2 * pi * k / n), sin(2 * pi * k / n)) for k in (0, 1, 5))
    u, v = (A[0] - F[0], A[1] - F[1]), (B[0] - F[0], B[1] - F[1])
    angle = degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v)))
    f = Fraction(angle).limit_denominator(50)
    assert abs(f - angle) < 1e-9
    s = f.numerator + f.denominator
    prime = sum(s % d == 0 for d in range(1, s + 1)) == 2
    return ', '.join(k for k, ok in zip('ABCDE', (s % 3 == 0, s % 7 == 0, s % 11 == 0, s % 13 == 0, prime)) if ok) or 'ไม่มี'
