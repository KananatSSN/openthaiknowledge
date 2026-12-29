"""ข้อ 29 — The characteristic equation is A³ − 5A² + 5A − I = 0, so A⁻¹ = A² − 5A + 5I: 1 + 25 + 25 = 51.

``check`` finds a, b, c from the first rows of A⁻¹, A², A and I."""
from fractions import Fraction

PARAMS = {'t': 2}
ANSWER = 51
VARIANTS = [{'t': 3}]


def solve(t=2):
    trace, minors, det = t + 3, (t - 1) + (2 * t - 1) + 1, t - 1
    return Fraction(1 + trace ** 2 + minors ** 2, det ** 2)


def check(t=2):
    A = ((t, 1, 1), (1, 1, 1), (1, 1, 2))
    sq = [sum(A[0][k] * A[k][j] for k in range(3)) for j in range(3)]
    det = t * (2 - 1) - (2 - 1) + (1 - 1)
    inv = [Fraction(1, det), Fraction(-1, det), Fraction(0, det)]
    assert all(sum(inv[k] * A[k][j] for k in range(3)) == (j == 0) for j in range(3))
    a = (inv[2] - inv[1]) / (sq[2] - sq[1])
    b = inv[1] - a * sq[1]
    c = inv[0] - a * sq[0] - b * t
    return a * a + b * b + c * c
