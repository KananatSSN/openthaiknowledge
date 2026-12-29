"""ข้อ 27 — Square the sum of three vectors: the angle between two sticks is the difference of their angles with the vertical.

``check`` adds coordinates."""
from math import cos, sin

PARAMS = {'left': False}                        # the middle stick leans to the left
ANSWER = '4'
VARIANTS = [{'left': True}]


def solve(left=False):
    return 'ไม่มี' if left else '4'


def check(left=False):
    ok = {'1', '2', '3', '4'}
    for a, b, c, A, B, C in ((2, 3, 1, 1.2, 0.6, 1.1), (1, 1, 4, 0.2, 0.9, 0.5)):
        x = a * sin(A) + (-b if left else b) * sin(B) + c * sin(C)
        y = a * cos(A) + b * cos(B) + c * cos(C)
        s = a * a + b * b + c * c
        o = (s, s + (a * sin(A)) ** 2 + (b * sin(B)) ** 2 + (c * sin(C)) ** 2,
             s + 2 * a * b * cos(A + B) + 2 * b * c * cos(B + C) + 2 * c * a * cos(C + A),
             s + 2 * a * b * cos(A - B) + 2 * b * c * cos(B - C) + 2 * c * a * cos(C - A))
        for i, v in enumerate(o, 1):
            if abs(v - x * x - y * y) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or 'ไม่มี'
