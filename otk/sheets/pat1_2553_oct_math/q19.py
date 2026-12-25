"""ข้อ 19 — Q = x² + x − 1, so ∫₀¹ (x² + x − 1)² dx = 1/5 + 1/2 − 1/3 − 1 + 1 = 11/30.

The coefficient −1 of x² is ``c``. ``check`` finds Q by trial and uses Boole's rule."""
from fractions import Fraction

PARAMS = {'c': -1}
ANSWER = Fraction(11, 30)
VARIANTS = [{'c': 1}, {'c': 3}, {'c': -3}]


def solve(c):
    q = Fraction(c - 1, 2)
    return Fraction(1, 5) + Fraction(1, 2) + Fraction(c, 3) + q + q * q


def check(c):
    for n in range(-40, 41):
        Q = (Fraction(n, 2), 1, 1)
        square = [sum(Q[i] * Q[k - i] for i in range(3) if 0 <= k - i < 3) for k in range(5)]
        if square[2:] == [c, 2, 1]:
            f = lambda x: sum(v * x ** k for k, v in enumerate(square))
            return sum(w * f(Fraction(k, 4)) for k, w in enumerate((7, 32, 12, 32, 7))) / 90
    return None
