"""ข้อ 34 — Ω = ∭ x = ∫₀¹∫₀^y x·h(y − x) dx dy = h/24 = 1/24. ``check``: Gauss–Legendre (exact for polynomials)."""

from otk.sheets._shared.calculus import gauss3

PARAMS = {"h": 1.0}
ANSWER = 1 / 24
VARIANTS = [{"h": 2.0}, {"h": 0.5}, {"h": 3.0}]


def solve(h=1.0):
    return h / 24


def check(h=1.0):
    return gauss3(lambda y, x, z: x, 0.0, 1.0, lambda y: 0.0, lambda y: y, lambda y, x: 0.0, lambda y, x: h * (y - x), n=6)
