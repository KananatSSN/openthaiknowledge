"""ข้อ 12 — AB⃗ = 3i⃗ + 4j⃗ and AC⃗ = 3i⃗ − 4j⃗; AD⃗ is the projection (9 − 16)/25 · AB⃗ = −(7/25)(3i⃗ + 4j⃗).

``A``, ``B``, ``C`` are the points. ``check`` finds D as the closest point of L to C."""
from fractions import Fraction

PARAMS = {'A': (-1, 1), 'B': (2, 5), 'C': (2, -3)}
ANSWER = (Fraction(-21, 25), Fraction(-28, 25))
VARIANTS = [{'C': (4, 0)}, {'B': (0, 3)}, {'A': (1, 1), 'C': (-2, 6)}]


def solve(A, B, C):
    u, w = (B[0] - A[0], B[1] - A[1]), (C[0] - A[0], C[1] - A[1])
    t = Fraction(u[0] * w[0] + u[1] * w[1], u[0] ** 2 + u[1] ** 2)
    return t * u[0], t * u[1]


def check(A, B, C):
    D = lambda t: (A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]))
    far = lambda t: (D(t)[0] - C[0]) ** 2 + (D(t)[1] - C[1]) ** 2
    y0, y1, y2 = far(Fraction(0)), far(Fraction(1)), far(Fraction(2))      # a parabola in t
    t = (3 * y0 - 4 * y1 + y2) / (2 * (y0 - 2 * y1 + y2))
    return D(t)[0] - A[0], D(t)[1] - A[1]
