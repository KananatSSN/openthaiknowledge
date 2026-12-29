"""ข้อ 9 — B(cos α, sin α), C(0, 1): AB = sin α, BC² = 2 − 2 sin α, and arc CD = β − π/2, so all three hold.

A is the foot of the perpendicular from B to the X axis and D lies at angle β. ``solve`` uses the
law of cosines; ``check`` measures lengths from coordinates at sample angles (degrees)."""
import math

PARAMS = {'alpha': 50, 'beta': 145}
ANSWER = 'ก, ข, ค'
VARIANTS = [{'alpha': 20}, {'beta': 100}, {'alpha': 80, 'beta': 170}]


def solve(alpha=50, beta=145):
    a, b = math.radians(alpha), math.radians(beta)
    chord = math.sqrt(2 - 2 * math.cos(math.pi / 2 - a))       # triangle OBC with sides 1, 1
    truth = {'ก': math.isclose(math.sqrt(1 - math.cos(a) ** 2), math.sin(a)),
             'ข': math.isclose(chord, math.sqrt(2 - 2 * math.sin(a))),
             'ค': math.isclose((beta - 90) / 360 * 2 * math.pi, b - math.pi / 2)}
    return ', '.join(k for k, t in truth.items() if t)


def check(alpha=50, beta=145):
    a, b = math.radians(alpha), math.radians(beta)
    B, C = (math.cos(a), math.sin(a)), (0.0, 1.0)
    A = (B[0], 0.0)
    n = 2000
    pts = [(math.cos(t), math.sin(t)) for t in (math.pi / 2 + (b - math.pi / 2) * i / n for i in range(n + 1))]
    arc = sum(math.dist(p, q) for p, q in zip(pts, pts[1:]))
    truth = {'ก': abs(math.dist(A, B) - math.sin(a)) < 1e-9,
             'ข': abs(math.dist(B, C) - math.sqrt(2 - 2 * math.sin(a))) < 1e-9,
             'ค': abs(arc - (b - math.pi / 2)) < 1e-5}
    return ', '.join(k for k, t in truth.items() if t)
