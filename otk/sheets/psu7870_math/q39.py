"""ข้อ 39 — OA ⊥ AB on y = x²/3 gives a(a + b) = −9; whole y needs 3 | a, b, so A = (3, 3), B = (−6, 12) (or the mirror image),
C = (−6, 3) and ACB has legs 9 and 9: 81/2.

The answer is the area (a tuple if several). ``d`` from y = x²/d. ``solve`` uses the divisors of d²; ``check`` tests every pair of
lattice points on the parabola."""

from fractions import Fraction

PARAMS = {'d': 3}
ANSWER = 40.5
VARIANTS = [{'d': 1}, {'d': 2}, {'d': 6}]


def solve(d=3):
    out = set()
    for a in range(-d * d, d * d + 1):
        if a == 0 or (d * d) % a:
            continue
        b = -(d * d) // a - a
        if b != a and (a * a) % d == 0 and (b * b) % d == 0:
            out.add(Fraction(abs(a - b) * abs(b * b - a * a), 2 * d))
    out = sorted(float(v) for v in out)
    return out[0] if len(out) == 1 else tuple(out)


def check(d=3):
    R = 2 * d * d + 2
    pts = [(x, x * x // d) for x in range(-R, R + 1) if (x * x) % d == 0]
    area = lambda P, Q, S: abs(P[0] * (Q[1] - S[1]) + Q[0] * (S[1] - P[1]) + S[0] * (P[1] - Q[1])) / 2
    out = set()
    for A in pts:
        for B in pts:
            if A == (0, 0) or B == A or B == (0, 0):
                continue
            if A[0] * (B[0] - A[0]) + A[1] * (B[1] - A[1]) == 0:
                for y in range(-R * R, R * R + 1):
                    if (A[0] - B[0]) * 0 + (A[1] - y) * (B[1] - y) == 0 and y != B[1]:
                        out.add(area(A, B, (B[0], y)))
    out = sorted(out)
    return out[0] if len(out) == 1 else tuple(out)
