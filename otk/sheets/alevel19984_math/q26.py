"""ข้อ 26 — The sides are as 4 : 5 : 6, so cos A = (25 + 36 − 16)/60 = 0.75.

``check`` builds the triangle."""
import math

PARAMS = {'sides': (4, 5, 6)}
ANSWER = 0.75
VARIANTS = [{'sides': (2, 3, 4)}, {'sides': (7, 5, 6)}, {'sides': (3, 7, 5)}]


def solve(sides=(4, 5, 6)):
    a, b, c = sides
    return (b * b + c * c - a * a) / (2 * b * c)


def check(sides=(4, 5, 6)):
    a, b, c = sides                              # A at 0, B at (c, 0), C at distance b
    lo, hi = 0.0, math.pi
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.dist((c, 0), (b * math.cos(mid), b * math.sin(mid))) < a else (lo, mid)
    return math.cos(lo)
