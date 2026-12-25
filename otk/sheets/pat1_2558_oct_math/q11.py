"""ข้อ 11 — (y − 2)² = −40(x − 6): V = (6, 2), F = (−4, 2). The distances from (4, 6) are √20 and √80, so a = 3√5 and
(x − 1)²/45 + (y − 2)²/20 = 1, that is 4x² + 9y² − 8x − 36y − 140 = 0.

The parabola is y² + Ey + Dx + G = 0. The answer is (centre x, centre y, a², b²). ``check`` finds V and F from the curve
itself."""
import math

PARAMS = {'E': -4, 'D': 40, 'G': -236, 'P': (4, 6)}
ANSWER = (1, 2, 45, 20)
VARIANTS = [{'P': (1, 5)}, {'D': -16, 'G': 20}, {'E': 6, 'D': 24, 'G': -39, 'P': (0, 1)}]


def solve(E, D, G, P):
    k = -E / 2
    v = (k * k - G) / D
    f = v - D / 4
    a = (math.dist(P, (v, k)) + math.dist(P, (f, k))) / 2
    return (v + f) / 2, k, a * a, a * a - ((v - f) / 2) ** 2


def check(E, D, G, P):
    x_of = lambda y: -(y * y + E * y + G) / D
    k = next(j / 4 for j in range(-200, 200) if abs(x_of(j / 4 + 1) - x_of(j / 4 - 1)) < 1e-12)
    v = x_of(k)
    # the chord through the focus parallel to the directrix is four times VF
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        t = (lo + hi) / 2                                # half the chord
        lo, hi = (t, hi) if 2 * abs(x_of(k + t) - v) < t else (lo, t)
    f = x_of(k + lo)
    c = abs(v - f) / 2
    total = math.dist(P, (v, k)) + math.dist(P, (f, k))
    lo, hi = 0.0, 1000.0
    for _ in range(200):                                 # the end of the minor axis
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 2 * math.hypot(c, t) < total else (lo, t)
    return (v + f) / 2, k, total * total / 4, lo * lo
