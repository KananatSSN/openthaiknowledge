"""ข้อ 6 — the condition says AB = BA: 1 + 2a = −2 and 1 + 2b = 5, so a = −3/2, b = 2 and det A = b − a = 3.5.

``q`` is the 2 in B. ``check`` tries a and b in tenths in the printed condition."""
from fractions import Fraction

PARAMS = {'q': 2}
ANSWER = Fraction(7, 2)
VARIANTS = [{'q': 1}, {'q': 5}, {'q': -1}]


def solve(q):
    return Fraction(q + 5, q)


def check(q):
    # in tenths: A = [10 a; 10 b], B = [10 −30; 10q 30]
    def mul(X, Y):
        return (X[0] * Y[0] + X[1] * Y[2], X[0] * Y[1] + X[1] * Y[3], X[2] * Y[0] + X[3] * Y[2], X[2] * Y[1] + X[3] * Y[3])
    B = (10, -30, 10 * q, 30)
    out = []
    for a in range(-50, 51):
        for b in range(-90, 91):
            A = (10, a, 10, b)
            C = tuple(x + y for x, y in zip(A, B))
            if all(s - 2 * t == u + v for s, t, u, v in zip(mul(C, C), mul(A, B), mul(A, A), mul(B, B))):
                out.append(Fraction(b - a, 10))
    return out[0] if len(out) == 1 else None
