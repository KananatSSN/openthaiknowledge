"""ข้อ 15 — completing the square: 9(x − 4)² − 16(y + 1)² = 144, so H is (x − 4)²/16 − (y + 1)²/9 = 1 with c = 5:
foci (9, −1), (−1, −1). E has centre (4, −1) and a = 5; e = 1/√5 gives c = √5 and b² = 20:
(x − 4)²/25 + (y + 1)²/20 = 1 (choice 3).

H: Ax² + Dx + Cy² + Ey = F (A > 0 > C, transverse axis horizontal); e² = e2. The answer is (h, k, a², b²).
``check`` finds H's centre from the zero gradient and its semi-axes by bisection on the curve."""
import math
from fractions import Fraction

PARAMS = {'A': 9, 'D': -72, 'C': -16, 'E': -32, 'F': 16, 'e2': Fraction(1, 5)}
ANSWER = (4, -1, 25, 20)
TOL = 1e-7
VARIANTS = [{'A': 16, 'D': -32, 'C': -9, 'E': 36, 'F': 164}, {'e2': Fraction(9, 25)},
            {'A': 5, 'D': 0, 'C': -4, 'E': 0, 'F': 20, 'e2': Fraction(1, 9)}]


def solve(A=9, D=-72, C=-16, E=-32, F=16, e2=Fraction(1, 5)):
    h, k = Fraction(-D, 2 * A), Fraction(-E, 2 * C)
    rhs = F + A * h * h + C * k * k                 # A(x − h)² + C(y − k)² = rhs
    a2, b2 = rhs / A, -rhs / C
    if a2 <= 0 or b2 <= 0:
        return None
    c2 = a2 + b2
    return (h, k, c2, c2 * (1 - e2))


def check(A=9, D=-72, C=-16, E=-32, F=16, e2=Fraction(1, 5)):
    H = lambda x, y: A * x * x + D * x + C * y * y + E * y - F
    h, k = -D / (2 * A), -E / (2 * C)               # ∂H/∂x = ∂H/∂y = 0

    def bis(g, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (lo, m) if g(lo) * g(m) <= 0 else (m, hi)
        return (lo + hi) / 2
    a = bis(lambda t: H(h + t, k), 1e-9, 1e4)                      # vertex
    x1 = h + a * math.sqrt(2)                                      # (x − h)²/a² = 2 → (y − k)² = b²
    b = bis(lambda t: H(x1, k + t), 1e-9, 1e4)
    c2 = a * a + b * b
    return (h, k, c2, c2 * (1 - float(e2)))
