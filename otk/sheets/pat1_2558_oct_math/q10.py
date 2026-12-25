"""ข้อ 10 — the centre is (−a/2, 3) and |−2a + 9 − 71| = 70 gives a = 4. Focus (−2, 3) and directrix y = 7:
(x + 2)² = −8(y − 5), that is x² + 4x + 8y − 36 = 0.

The line is 4x + 3y = L at distance d, and the directrix is y = q. The answer is (D, E, F) of x² + Dx + Ey + F = 0.
``check`` finds a by trial and reads the coefficients off the equal-distance condition."""
from fractions import Fraction

PARAMS = {'L': 71, 'd': 14, 'q': 7}
ANSWER = (4, 8, -36)
VARIANTS = [{'q': -1}, {'L': 60}, {'d': 16, 'q': 5}]


def solve(L, d, q):
    a = Fraction(5 * d + 9 - L, 2)
    return a, 2 * (q - 3), a * a / 4 + 9 - q * q


def check(L, d, q):
    fits = [Fraction(k, 2) for k in range(1, 400) if abs(4 * Fraction(-k, 4) + 9 - L) == 5 * d]
    assert len(fits) == 1
    h = -fits[0] / 2
    g = lambda x, y: (x - h) ** 2 + (y - 3) ** 2 - (y - q) ** 2
    return g(1, 0) - g(0, 0) - 1, g(0, 1) - g(0, 0), g(0, 0)
