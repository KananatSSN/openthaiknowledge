"""ข้อ 23 — x³ − 2x² + 3x − 2 = (x − 1)(x² − x + 2): x = 1 and x = (1 ± i√7)/2 (the complex roots, following item 11).

The answer is (the real root, the complex root with positive imaginary part). ``solve`` divides and uses the quadratic formula;
``check`` runs Newton's method from complex starts.
"""

import cmath

PARAMS = {"coef": (1, -2, 3, -2)}
ANSWER = (1, complex(0.5, 7 ** 0.5 / 2))
VARIANTS = [{"coef": (1, -3, 7, -5)}, {"coef": (1, 0, 1, -2)}, {"coef": (1, 1, 0, -2)}]
TOL = 1e-9


def _div1(coef):
    a, b, c, d = coef
    q = [a, b + a, c + b + a]
    return q if q[2] + d == 0 else None


def solve(coef=(1, -2, 3, -2)):
    a, b, c = _div1(coef)
    z = (-b + cmath.sqrt(b * b - 4 * a * c)) / (2 * a)
    return (1, z if z.imag > 0 else z.conjugate())


def check(coef=(1, -2, 3, -2)):
    p = lambda z: ((coef[0] * z + coef[1]) * z + coef[2]) * z + coef[3]
    dp = lambda z: (3 * coef[0] * z + 2 * coef[1]) * z + coef[2]
    for k in range(36):
        z = 2 * cmath.exp(1j * (k * 10 + 5) * cmath.pi / 180)
        for _ in range(200):
            z -= p(z) / dp(z)
        if abs(p(z)) < 1e-12 and z.imag > 1e-9:
            return (1, z)
    return None
