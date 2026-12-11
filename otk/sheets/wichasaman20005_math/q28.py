"""ข้อ 28 — P(1) = −1. (ก) −P(1) = 1 ≠ −1 ✗; (ข) P(1)² = 1 ✓; (ค) x + 1 into P(−x) leaves P(1) = −1 ≠ 1 ✗;
(ง) −P(−(−1)) = 1 ✓: two are true.

``r`` = P(1), ``claims`` the four printed remainders. ``check`` takes a concrete P with P(1) = r and does the four
polynomial long divisions."""

PARAMS = {'r': -1, 'claims': (-1, 1, 1, 1)}
ANSWER = 2
VARIANTS = [{'r': 1}, {'r': 2}, {'claims': (1, 1, -1, 1)}]


def solve(r=-1, claims=(-1, 1, 1, 1)):
    return sum(x == y for x, y in zip((-r, r * r, r, -r), claims))


def divide(coef, root):
    """Remainder of dividing a polynomial (coefficients high → low) by x − root, by long division."""
    rem = list(coef)
    for i in range(len(rem) - 1):
        q = rem[i]
        rem[i] = 0
        rem[i + 1] += q * root
    return rem[-1]


def check(r=-1, claims=(-1, 1, 1, 1)):
    P = [2, -3, 0, 5]
    P[-1] += r - sum(P)                       # make P(1) = r
    neg = [-c for c in P]
    sq = [0] * (2 * len(P) - 1)
    for i, a in enumerate(P):
        for j, b in enumerate(P):
            sq[i + j] += a * b
    deg = len(P) - 1
    Pm = [c * (-1) ** (deg - i) for i, c in enumerate(P)]     # P(−x)
    rems = (divide(neg, 1), divide(sq, 1), divide(Pm, -1), divide([-c for c in Pm], -1))
    return sum(x == y for x, y in zip(rems, claims))
