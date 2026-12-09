"""ข้อ 1.1 — y = mx + b through (2, 90) and (8, 210): m = 120/6 = 20, b = 50, so y = 20x + 50.

The answer is (m, b). ``solve`` uses the two-point slope; ``check`` solves the 2 × 2 system by Cramer's rule in exact arithmetic.
"""

from fractions import Fraction

PARAMS = {"p": (2, 90), "q": (8, 210)}
ANSWER = (20, 50)
VARIANTS = [{"q": (5, 150)}, {"p": (1, 40), "q": (3, 80)}, {"p": (0, 30), "q": (10, 280)}]


def solve(p=(2, 90), q=(8, 210)):
    m = Fraction(q[1] - p[1], q[0] - p[0])
    b = p[1] - m * p[0]
    return (int(m) if m.denominator == 1 else float(m), int(b) if b.denominator == 1 else float(b))


def check(p=(2, 90), q=(8, 210)):
    (x1, y1), (x2, y2) = p, q
    det = Fraction(x1 - x2)
    m, b = (y1 - y2) / det, (x1 * y2 - x2 * y1) / det
    return (int(m) if m.denominator == 1 else float(m), int(b) if b.denominator == 1 else float(b))
