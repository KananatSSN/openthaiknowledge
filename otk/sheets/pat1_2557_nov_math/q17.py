"""ข้อ 17 — y = m(x + 2) − 4 meets the axes at 4/m − 2 and 2m − 4 (signed intercepts); their sum is 3 for m = 4 (m = ½ is not
whole). A = (−1, 0), B = (0, 4), and L₂ is 17/√17 away: area ½·√17·√17 = 8.5.

``total`` is the 3 and L₂ passes through (0, c). ``check`` tries whole slopes and finds C on the perpendicular bisector."""
import math
from fractions import Fraction

PARAMS = {'total': 3, 'c': -13}
ANSWER = Fraction(17, 2)
VARIANTS = [{'c': 6}, {'total': Fraction(4, 3)}, {'total': Fraction(24, 5), 'c': 0}]


def solve(total, c):
    s = 6 + total                                        # 2m² − sm + 4 = 0
    d = s * s - 32
    m = (s + Fraction(math.isqrt(Fraction(d).numerator), math.isqrt(Fraction(d).denominator))) / 4
    # base |AB| = |x_A|√(1 + m²) and height |y_B − c|/√(1 + m²)
    return abs(4 / m - 2) * abs(2 * m - 4 - c) / 2


def check(total, c):
    fits = [m for m in range(1, 100) if Fraction(4, m) - 2 + 2 * m - 4 == total]
    assert len(fits) == 1
    m = fits[0]
    a, b = Fraction(4, m) - 2, Fraction(2 * m - 4)
    # C = (x, mx + c) with (x − a)² + y² = x² + (y − b)²: −2ax + a² = −2by + b²
    x = (b * b - a * a - 2 * b * c) / (2 * b * m - 2 * a)
    y = m * x + c
    assert (x - a) ** 2 + y ** 2 == x ** 2 + (y - b) ** 2
    return abs((0 - a) * (y - 0) - (x - a) * (b - 0)) / 2
