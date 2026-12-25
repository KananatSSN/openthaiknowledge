"""ข้อ 10 — (x − 2)² − y²/2 = 1. On y = √2 the asymptotes are at x = 1, 3 and the curve at x = 2 ± √2, so c = 1, a² = 2, b² = 1:
(x − 2)² + 2(y − √2)² = 2, that is x² + 2y² − 4x − 4√2y + 6 = 0.

The curve is y² − 2x² + 8x − K = 0 (K < 8), cut by y = ``level``. The answer is (B, D, E, F) of
x² + By² + Dx + Ey + F = 0. ``check`` finds the four points and tests two points of the ellipse by focal distances."""
import math

PARAMS = {'K': 6, 'level': math.sqrt(2)}
ANSWER = (2, -4, -4 * math.sqrt(2), 6)
VARIANTS = [{'level': 1}, {'K': 0}, {'K': 7, 'level': 3}]


def solve(K, level):
    a2, b2 = (level ** 2 + 8 - K) / 2, (8 - K) / 2
    r = a2 / b2
    return r, -4, -2 * r * level, 4 + r * level ** 2 - a2


def check(K, level):
    # P and Q: 2x² − 8x + K − level² = 0; A and B: level = ±√2 (x − 2)
    d = math.sqrt(64 - 8 * (K - level ** 2))
    P, Q = (8 - d) / 4, (8 + d) / 4
    A, B = 2 - level / math.sqrt(2), 2 + level / math.sqrt(2)
    total = Q - P                                        # the sum of the focal distances is 2a
    mid = (P + Q) / 2
    lo, hi = 0.0, 100.0
    for _ in range(100):                                 # the end of the minor axis
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 2 * math.hypot(t, (B - A) / 2) < total else (lo, t)
    # x² + Ry² + Dx + Ey + F vanishes at Q, P, (mid, level ± t)
    D = -(P + Q)
    R = -(mid * mid + D * mid - P * P - D * P) / (lo * lo)
    E = -2 * R * level
    F = -(P * P + R * level ** 2 + D * P + E * level)
    return R, D, E, F
