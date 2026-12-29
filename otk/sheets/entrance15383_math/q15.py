"""ข้อ 15 — a circle on AB as diameter: centre (1, −1), radius √10; the range is [−1 − √10, −1 + √10].

``check`` turns a right angle at C round and records the extremes."""
from math import cos, pi, sin, sqrt

PARAMS = {'A': (-2, 0), 'B': (4, -2)}
ANSWER = 'ก'
VARIANTS = [{'A': (-2, 2), 'B': (4, 0)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(A=(-2, 0), B=(4, -2)):
    h, k = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    r2 = ((A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2) / 4
    return _label(h == 1 and r2 == 10, h == k)


def check(A=(-2, 0), B=(4, -2)):
    xs, ys = [], []
    for i in range(36000):
        # the foot of the perpendicular from B to the line through A at this angle
        u = cos(i * pi / 36000), sin(i * pi / 36000)
        t = (B[0] - A[0]) * u[0] + (B[1] - A[1]) * u[1]
        xs.append(A[0] + t * u[0])
        ys.append(A[1] + t * u[1])
    first = abs(min(xs) - 1 + sqrt(10)) < 1e-5 and abs(max(xs) - 1 - sqrt(10)) < 1e-5
    return _label(first, abs(min(xs) - min(ys)) < 1e-5 and abs(max(xs) - max(ys)) < 1e-5)
