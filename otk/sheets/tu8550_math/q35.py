"""ข้อ 35 — l₂ has slope 2/3 (perpendicular to −3/2) through the vertex (−3, 5): 2x − 3y + 21 = 0, so A + B + C = 26.

The answer is A + B + C. ``check`` tests the line through two points."""

from fractions import Fraction

PARAMS = {'l1': (3, 2), 'par': (2, 12, 23)}
ANSWER = 26
VARIANTS = [{'l1': (1, 2)}, {'par': (1, 2, 4)}, {'l1': (5, 3), 'par': (1, -4, 9)}]
NOTE = 'Variants keep A, B, C counting numbers.'


def solve(l1=(3, 2), par=(2, 12, 23)):
    import math
    a, b, c = par
    vx = Fraction(-b, 2 * a)
    vy = a * vx * vx + b * vx + c
    # perpendicular to p x + q y = 0 has direction (p, q): q x - p y + C = 0
    p, q = l1
    A, B = q, p
    C = -(A * vx - B * vy)
    g = math.gcd(math.gcd(int(A * C.denominator), int(B * C.denominator)), int(C * C.denominator))
    A, B, C = A * C.denominator // g, B * C.denominator // g, C * C.denominator // g
    if A < 0:
        A, B, C = -A, -B, -C
    return int(A + B + C)


def check(l1=(3, 2), par=(2, 12, 23)):
    import math
    a, b, c = par
    vx = -b / (2 * a)
    vy = a * vx * vx + b * vx + c
    p, q = l1
    P1, P2 = (vx, vy), (vx + p, vy + q)
    for A in range(1, 50):
        for B in range(1, 50):
            for C in range(1, 200):
                if math.gcd(math.gcd(A, B), C) == 1 and all(abs(A * x - B * y + C) < 1e-9 for x, y in (P1, P2)):
                    return A + B + C
    return None
