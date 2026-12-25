"""ข้อ 3 — a = b for asymptotes at a right angle, so c = a√2 and the foci are 20√2·√2 = 40 apart.

``v`` is the distance of the vertices. ``check`` finds the foci of x² − y² = a² from two of its points."""
import math

PARAMS = {'v': 20 * math.sqrt(2)}
ANSWER = 40
VARIANTS = [{'v': 2}, {'v': 7 * math.sqrt(2)}, {'v': 10}]


def solve(v):
    return v * math.sqrt(2)


def check(v):
    a = v / 2
    out = []
    for x in (1.5 * a, 4 * a):
        y = math.sqrt(x * x - a * a)
        lo, hi = a, 10 * a                                # the difference of the distances grows with c
        for _ in range(200):
            c = (lo + hi) / 2
            lo, hi = (c, hi) if math.hypot(x + c, y) - math.hypot(x - c, y) < v else (lo, c)
        out.append(2 * lo)
    return out[0] if abs(out[0] - out[1]) < 1e-6 else None
