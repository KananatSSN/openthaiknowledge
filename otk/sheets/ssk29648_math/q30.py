"""ข้อ 1.30 — A : B : C = 2 : 40 : 100 of 2485 seats gives 35, 700 and 1750: only statement 3 (35 × 1200 = 42000) holds.

The answer is the true statement. ``check`` tries seat counts."""

from fractions import Fraction

PARAMS = {'n': 2485, 'ab': (1, 20), 'bc': (2, 5)}
ANSWER = 3
VARIANTS = [{'n': 4970}, {'n': 1785, 'bc': (2, 3)}, {'n': 1260, 'ab': (1, 10)}]


def solve(n=2485, ab=(1, 20), bc=(2, 5)):
    a = Fraction(ab[0] * bc[0], 1)
    b = Fraction(ab[1] * bc[0], 1)
    c = Fraction(ab[1] * bc[1], 1)
    k = n / (a + b + c)
    A, B, C = a * k, b * k, c * k
    sts = [B - A == 625, B + C == 2400, A * 1200 == 42000, B * 1000 == 71000]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(n=2485, ab=(1, 20), bc=(2, 5)):
    for A in range(1, n):
        B = A * ab[1] / ab[0]
        C = B * bc[1] / bc[0]
        if abs(A + B + C - n) < 1e-9:
            sts = [B - A == 625, B + C == 2400, A * 1200 == 42000, B * 1000 == 71000]
            ok = [i + 1 for i, s in enumerate(sts) if s]
            return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
    return None
