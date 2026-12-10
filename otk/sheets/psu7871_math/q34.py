"""ข้อ 34 — the asymptotes have slope ±√(6/5); √6 x + √5 y = 10 is parallel to one of them and so meets the hyperbola once. The others
are neither parallel nor tangent (20p² − 24q² ≠ r²), so they meet it twice or not at all.

The answer is the option meeting it once. Each option is (p², q², r) for √(p²)x + √(q²)y = r. ``solve`` substitutes exactly;
``check`` counts sign changes along both branches."""

from fractions import Fraction

PARAMS = {'A': 20, 'B': 24, 'opts': ((3, 2, 4), (5, 3, 6), (6, 5, 10), (7, 6, 12), (8, 7, 14))}
ANSWER = 3
VARIANTS = [{'opts': ((6, 5, 10), (5, 6, 2), (1, 1, 0), (6, 5, 0), (2, 3, 7))}, {'opts': ((8, 7, 14), (7, 6, 12), (6, 5, 10), (5, 3, 6), (3, 2, 4))}, {'A': 5, 'B': 6, 'opts': ((6, 5, 2), (1, 1, 1), (2, 1, 3), (5, 4, 3), (1, 1, 0))}]


def solve(A=20, B=24, opts=((3, 2, 4), (5, 3, 6), (6, 5, 10), (7, 6, 12), (8, 7, 14))):
    out = []
    for P, Q, r in opts:
        # x²/A − (r − px)²/(QB) = 1 with p² = P: k2 x² + k1 x + k0 = 0, and k1² = 4 P r²/(QB)²
        k2 = Fraction(1, A) - Fraction(P, Q * B)
        k1sq = Fraction(4 * P * r * r, (Q * B) ** 2)
        k0 = -Fraction(r * r, Q * B) - 1
        if k2 == 0:
            n = 1 if k1sq != 0 else 0
        else:
            d = k1sq - 4 * k2 * k0
            n = 2 if d > 0 else (1 if d == 0 else 0)
        out.append(n)
    good = [i + 1 for i, n in enumerate(out) if n == 1]
    return good[0] if len(good) == 1 else (tuple(good) if good else None)


def check(A=20, B=24, opts=((3, 2, 4), (5, 3, 6), (6, 5, 10), (7, 6, 12), (8, 7, 14))):
    import numpy as np
    out = []
    t = np.linspace(-30, 30, 3000001)
    for P, Q, r in opts:
        n = 0
        for s in (1, -1):
            x, y = s * np.sqrt(A) * np.cosh(t), np.sqrt(B) * np.sinh(t)
            h = np.sqrt(P) * x + np.sqrt(Q) * y - r
            n += int(np.sum(np.sign(h[1:]) != np.sign(h[:-1])))
        out.append(n)
    good = [i + 1 for i, n in enumerate(out) if n == 1]
    return good[0] if len(good) == 1 else (tuple(good) if good else None)
