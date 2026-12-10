"""ข้อ 8 — Ω = ∭ x บนทรงสี่หน้าของข้อ 6: ∫₀¹ x ∫₀^x h y dy dx = h/8 = 1/8 (h = 1).

``check`` integrates over 0 ≤ y ≤ 1, y ≤ x ≤ 1, 0 ≤ z ≤ hy with Gauss–Legendre (exact for polynomials).
"""

from otk.sheets._shared.calculus import gauss3

PARAMS = {"h": 1.0}
ANSWER = 0.125
VARIANTS = [{"h": 2.0}, {"h": 0.5}, {"h": 3.0}]


def solve(h=1.0):
    return h / 8


def check(h=1.0):
    return gauss3(lambda y, x, z: x, 0.0, 1.0, lambda y: y, lambda y: 1.0, lambda y, x: 0.0, lambda y, x: h * y, n=6)
