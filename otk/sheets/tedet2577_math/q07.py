"""ข้อ 7 — Three triangles without the angles A, B and C: 540° − 180°.

``check`` measures in triangles of several shapes; c is the number of angles taken in each corner triangle."""
from cmath import phase, rect
from math import degrees, pi

PARAMS = {'c': 2}
ANSWER = 360
VARIANTS = [{'c': 3}]


def solve(c=2):
    return 540 - 180 * (3 - c)


def check(c=2):
    out = set()
    for s in (0.2, 0.3, 0.4):
        P = [rect(2 + k % 2, 2 * pi * k / 3 + s * k / 9) for k in range(3)]
        total = 0.0
        for k in range(3):
            V, L, N = P[k], P[k - 1], P[(k + 1) % 3]
            a, b = V + s * (L - V), V + (s + 0.1) * (N - V)
            angles = [abs(phase((V - a) / (b - a))), abs(phase((V - b) / (a - b))), abs(phase((a - V) / (b - V)))]
            total += sum(angles[:c])
        out.add(round(degrees(total), 6))
    return out.pop() if len(out) == 1 else None

