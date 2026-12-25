"""ข้อ 14 — z² = 2i and z⁴ = −4, so z⁴ − 2z² + 4z = −4 − 4i + 4 + 4i = 0: choice 1.

``z`` is (real part, imaginary part). The answer lists the equations it solves. ``solve`` splits z³ ± 2z ± 4 into parts; ``check`` uses
complex numbers."""
PARAMS = {'z': (1, 1)}
ANSWER = (1,)
VARIANTS = [{'z': (-1, 1)}, {'z': (0, 0)}, {'z': (2, 0)}]
SIGNS = ((-1, 1), (-1, -1), (1, -1), (1, 1))


def solve(z):
    a, b = z
    return tuple(i for i, (s, t) in enumerate(SIGNS, 1)
                 if z == (0, 0) or (a ** 3 - 3 * a * b * b + 2 * s * a + 4 * t, 3 * a * a * b - b ** 3 + 2 * s * b) == (0, 0))


def check(z):
    w = complex(*z)
    return tuple(i for i, (s, t) in enumerate(SIGNS, 1) if abs(w ** 4 + 2 * s * w ** 2 + 4 * t * w) < 1e-9)
