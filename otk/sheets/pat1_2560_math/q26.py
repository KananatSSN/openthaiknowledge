"""ข้อ 26 — squaring twice gives (2x − 5)² = 2x + 7, x = 1 or 9/2; only 9/2 fits, and (9/2)² = 20.25.

The equation is √(px + q) − √(rx + s) = 1. ``check`` scans the printed equation."""
import math

PARAMS = {'p': 6, 'q': -2, 'r': 2, 's': 7}
ANSWER = 20.25
TOL = 1e-7
VARIANTS = [{'q': 1, 's': 0}, {'p': 3, 'q': 1, 'r': 1, 's': 1}, {'p': 5, 'q': 4, 'r': 1, 's': 2}]


def solve(p, q, r, s):
    A, B = p - r, q - s - 1                              # (Ax + B)² = 4(rx + s)
    b, c = 2 * A * B - 4 * r, B * B - 4 * s
    d = math.sqrt(b * b - 4 * A * A * c)
    total = 0
    for x in {(-b - d) / (2 * A * A), (-b + d) / (2 * A * A)}:
        if p * x + q >= 0 and r * x + s >= 0 and abs(math.sqrt(p * x + q) - math.sqrt(r * x + s) - 1) < 1e-9:
            total += x * x
    return total


def check(p, q, r, s):
    start = max(-q / p, -s / r)
    g = lambda x: math.sqrt(max(0, p * x + q)) - math.sqrt(max(0, r * x + s)) - 1
    xs = [start + k * k / 10 ** 5 for k in range(2001)]
    total = 0
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0 or g(b) == 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(b) < 0 else (a, m)
            total += b * b
    return total
