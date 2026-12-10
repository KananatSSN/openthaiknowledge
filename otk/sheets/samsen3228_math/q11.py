"""ข้อ 11 — figure 1 is 4 × 10 with shaded triangles ½·4·2 = 4 and ½·4·7 = 14: A = 18; figure 2 is 5 × 12 less its inscribed kite (half):
B = 30. Then 2AB = 1080, A² + B² = 1224 and (A + B)² = 2304 hold, but B² − A² = 576, not 570 (statement 3 is false).

The answer is the false statement. The figures are read as the transcript describes them. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'f1': (4, 2, 7), 'f2': (5, 12)}
ANSWER = 3
VARIANTS = [{'f1': (4, 2, 8)}, {'f2': (6, 12)}, {'f1': (2, 2, 7)}]


def solve(f1=(4, 2, 7), f2=(5, 12)):
    w, h1, h2 = f1
    A = Fraction(w * h1, 2) + Fraction(w * h2, 2)
    B = Fraction(f2[0] * f2[1], 2)
    sts = [2 * A * B == 1080, A * A + B * B == 1224, B * B - A * A == 570, (A + B) ** 2 == 2304]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(f1=(4, 2, 7), f2=(5, 12)):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    w, h1, h2 = f1
    H = 10
    A = shoe([(0, H), (w, H), (0, H - h1)]) + shoe([(0, 0), (w, 0), (w, h2)])
    W2, H2 = f2
    B = W2 * H2 - shoe([(W2 / 2, 0), (W2, H2 / 2), (W2 / 2, H2), (0, H2 / 2)])
    sts = [abs(2 * A * B - 1080) < 1e-9, abs(A * A + B * B - 1224) < 1e-9, abs(B * B - A * A - 570) < 1e-9, abs((A + B) ** 2 - 2304) < 1e-9]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
