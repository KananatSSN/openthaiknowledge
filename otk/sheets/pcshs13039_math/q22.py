"""ข้อ 2.7 — adding the equations gives 99(x + y) = 8118, x + y = 82, so A² = 8·82³/41³ = 64 and A = 8.

The answer is A. ``check`` solves the system with numpy."""

from fractions import Fraction

PARAMS = {'e1': (56, 43, 2016), 'e2': (43, 56, 6102)}
ANSWER = 8
VARIANTS = [{'e1': (56, 43, 2100)}, {'e2': (43, 56, 6018)}, {'e1': (56, 43, 1932)}]
NOTE = 'The exponents of the last line are blurred; read as A² = (8/41³)(x + y)³.'


def solve(e1=(56, 43, 2016), e2=(43, 56, 6102)):
    import math
    s = Fraction(e1[2] + e2[2], e1[0] + e1[1])
    A2 = 8 * s ** 3 / 41 ** 3
    r = math.isqrt(int(A2)) if A2.denominator == 1 else None
    return r if r is not None and r * r == A2 else float(A2) ** 0.5


def check(e1=(56, 43, 2016), e2=(43, 56, 6102)):
    import numpy as np
    x, y = np.linalg.solve([e1[:2], e2[:2]], [e1[2], e2[2]])
    A = (8 * (x + y) ** 3 / 41 ** 3) ** 0.5
    return int(round(A)) if abs(A - round(A)) < 1e-9 else A
