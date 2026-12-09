"""ข้อ 7 — A open, B closed ⇒ A − B = A ∩ (R − B) is open (an intersection of two open sets).

The answer is the verdict for A = (a₀, a₁) and B = [b₀, b₁] (closed) or (b₀, b₁) (open); printed: A, B arbitrary, B closed. ``solve``
uses the argument (and, for an open B, that A − B fails to be open exactly when an end point of B lies in A); ``check`` tests every
grid point of A − B (step 1/8) for a neighbourhood of radius 10⁻⁹ inside A − B.
"""

from fractions import Fraction

PARAMS = {"A": (0, 3), "B": (1, 2), "closed": True}
ANSWER = "open"
VARIANTS = [{"B": (-1, 1)}, {"closed": False}, {"B": (4, 5), "closed": False}]
NOTE = "B closed is the paper's case; the variants also try an open B, where the answer can change."


def solve(A=(0, 3), B=(1, 2), closed=True):
    if closed:
        return "open"
    return "not open" if any(A[0] < b < A[1] for b in B) else "open"


def check(A=(0, 3), B=(1, 2), closed=True):
    def inB(p):
        return B[0] <= p <= B[1] if closed else B[0] < p < B[1]

    def inD(p):
        return A[0] < p < A[1] and not inB(p)

    eps = Fraction(1, 10 ** 9)
    pts = [Fraction(k, 8) for k in range(8 * (A[0] - 1), 8 * (A[1] + 1) + 1)]
    return "open" if all(inD(p - eps) and inD(p + eps) for p in pts if inD(p)) else "not open"
