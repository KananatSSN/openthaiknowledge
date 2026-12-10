"""ข้อ 23 — the first is the ellipse with foci 1 + 2i, 3 + 2i and major axis 4; the second the hyperbola with foci 2 ± 4i and
difference 4. Substituting gives 13y² − 16y − 32 = 0; only the root y ≈ 2.30 gives real x, twice: 2 solutions.

The answer is the count. ``s`` is the ellipse's sum and ``d`` the hyperbola's difference. ``solve`` substitutes; ``check`` walks round
the ellipse and counts sign changes."""

PARAMS = {'s': 4, 'd': 4}
ANSWER = 2
VARIANTS = [{'d': 2}, {'s': 6}, {'s': 3, 'd': 6}]


def solve(s=4, d=4):
    import numpy as np
    # ellipse centre (2, 2), a = s/2, c = 1 ; hyperbola centre (2, 0), vertical, A = d/2, C = 4
    a2, b2 = (s / 2) ** 2, (s / 2) ** 2 - 1
    A2, B2 = (d / 2) ** 2, 16 - (d / 2) ** 2
    # u = (x − 2)² = B2 (y²/A2 − 1) ; u/a2 + (y − 2)²/b2 = 1
    poly = np.polyadd(np.array([B2 / A2, 0, -B2]) / a2, np.array([1, -4, 4]) / b2)
    poly = np.polysub(poly, [0, 0, 1])
    n = 0
    for y in np.roots(poly):
        if abs(y.imag) < 1e-9:
            u = B2 * (y.real ** 2 / A2 - 1)
            n += 2 if u > 1e-12 else (1 if abs(u) <= 1e-12 else 0)
    return n


def check(s=4, d=4):
    import math
    a = s / 2
    b = math.sqrt(a * a - 1)
    h = lambda t: abs(math.dist((2 + a * math.cos(t), 2 + b * math.sin(t)), (2, 4)) - math.dist((2 + a * math.cos(t), 2 + b * math.sin(t)), (2, -4))) - d
    ts = [2 * math.pi * i / 200000 + 1e-7 for i in range(200001)]
    return sum(1 for t1, t2 in zip(ts, ts[1:]) if (h(t1) > 0) != (h(t2) > 0))
