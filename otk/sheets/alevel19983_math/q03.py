"""ข้อ 3 — z⁶ = −1 in the first quadrant is cis 30°, so z⁴ + z² + 1 = cis 120° + cis 60° + 1 = 1 + √3 i.

The answer is (real part, imaginary part). ``check`` picks z from the six roots."""
import cmath
import math

PARAMS = {'m': 4, 'n': 2}
ANSWER = (1, math.sqrt(3))
VARIANTS = [{'m': 2, 'n': 1}, {'m': 8}, {'m': 3, 'n': 6}]


def solve(m=4, n=2):
    a, b = math.radians(30 * m), math.radians(30 * n)
    return (math.cos(a) + math.cos(b) + 1, math.sin(a) + math.sin(b))


def check(m=4, n=2):
    roots = [cmath.exp(1j * math.pi * (2 * k + 1) / 6) for k in range(6)]
    z, = [z for z in roots if z.real > 1e-9 and z.imag > 1e-9]
    assert abs(z ** 6 + 1) < 1e-9
    w = z ** m + z ** n + 1
    return (w.real, w.imag)
