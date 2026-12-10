"""ข้อ 22 — the shaded region's boundary is a 150° arc of the big circle (27.5), half the small circle (11), a radius (10.5) and
the rest of the diameter beyond the small circle (10.5 − 7 = 3.5): 52.5.

The answer is the perimeter (π = 22/7). The figure is read as: the radius at 30° to the diameter cuts off a 150° arc, and the small
circle sits on the diameter touching the big one. ``check`` walks the boundary in short chords and rescales π."""

from fractions import Fraction

PARAMS = {'D': 21, 'r': (7, 2), 'angle': 30}
ANSWER = 52.5
VARIANTS = [{'D': 28}, {'r': (5, 1)}, {'angle': 60}]
TOL = 1e-4
NOTE = 'The figure is read as the transcript describes it; this reading gives the printed answer.'


def solve(D=21, r=(7, 2), angle=30):
    pi = Fraction(22, 7)
    R = Fraction(D, 2)
    rr = Fraction(*r)
    v = 2 * pi * R * Fraction(180 - angle, 360) + pi * rr + R + (R - 2 * rr)
    return float(v)


def check(D=21, r=(7, 2), angle=30):
    import math
    R = D / 2
    rr = r[0] / r[1]
    def arc(cx, cy, rad, a0, a1, n=20000):
        pts = [(cx + rad * math.cos(a0 + (a1 - a0) * i / n), cy + rad * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
        return sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    curved = arc(0, 0, R, math.radians(180 + angle), math.radians(360)) + arc(R - rr, 0, rr, 0, math.pi)
    straight = math.dist((0, 0), (R * math.cos(math.radians(180 + angle)), R * math.sin(math.radians(180 + angle)))) + (R - 2 * rr)
    return curved * (22 / 7) / math.pi + straight
