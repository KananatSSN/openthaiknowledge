"""ข้อ 34 — (x − √3)³ = 2 gives (x³ + 9x − 2)² = 3(3x² + 3)²: x⁶ − 9x⁴ − 4x³ + 27x² − 36x − 23.

``a`` and ``b`` are the 2 and 3. The answer lists the coefficients from x⁶. ``check`` multiplies the factors of the six conjugates."""
import cmath
import math

PARAMS = {'a': 2, 'b': 3}
ANSWER = (1, 0, -9, -4, 27, -36, -23)
VARIANTS = [{'a': 3, 'b': 2}, {'a': 5, 'b': 7}, {'a': 4, 'b': 5}]


def solve(a, b):
    p, q = (-a, 3 * b, 0, 1), (b, 0, 3)                   # x³ + 3bx − a and 3x² + b, from the constant up
    out = [0] * 7
    for i, u in enumerate(p):
        for j, v in enumerate(p):
            out[i + j] += u * v
    for i, u in enumerate(q):
        for j, v in enumerate(q):
            out[i + j] -= b * u * v
    return tuple(reversed(out))


def check(a, b):
    poly = [1]
    for k in range(3):
        for s in (1, -1):
            r = a ** (1 / 3) * cmath.exp(2j * math.pi * k / 3) + s * math.sqrt(b)
            poly = [u - r * v for u, v in zip(poly + [0], [0] + poly)]
    assert all(abs(c - round(c.real)) < 1e-6 for c in poly)
    return tuple(round(complex(c).real) for c in poly)
