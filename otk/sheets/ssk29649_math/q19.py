"""ข้อ 1.19 — the kite fills half of 11 × 6, so A = 33; figure 2 is 10 × 5 with shaded triangles ½ × 2 × 5 and ½ × 7 × 5, so B = 22.5.
(A + B)(A − B) = 55.5 × 10.5 = 582.75 (option 3); the others fail.

The answer is the true option. The figures are read as the transcript describes them. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'r1': (11, 6), 'r2': (10, 5), 't2': (2, 7)}
ANSWER = 3
VARIANTS = [{'r1': (12, 6)}, {'t2': (3, 7)}, {'r2': (10, 6)}]


def solve(r1=(11, 6), r2=(10, 5), t2=(2, 7)):
    A = Fraction(r1[0] * r1[1], 2)
    B = Fraction(t2[0] * r2[1], 2) + Fraction(t2[1] * r2[1], 2)
    sts = [2 * B + (A - B) == Fraction(131, 2), (B + A) + (A - B) == 67, (A + B) * (A - B) == Fraction(58275, 100), A * B - A == Fraction(70925, 100)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(r1=(11, 6), r2=(10, 5), t2=(2, 7)):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    w, h = r1
    kite = shoe([(0, h / 2), (3.0, 0), (w, h / 2), (3.0, h)])
    A = w * h - kite
    W, H = r2
    B = shoe([(0, H), (0, 0), (t2[0], 0)]) + shoe([(W - t2[1], H), (W, H), (W, 0)])
    c = lambda x, y: abs(x - y) < 1e-9
    sts = [c(2 * B + (A - B), 65.5), c((B + A) + (A - B), 67), c((A + B) * (A - B), 582.75), c(A * B - A, 709.25)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
