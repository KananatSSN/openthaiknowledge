"""ข้อ 12 — z + √3/2 = ±i/2 and Im z > 0, so z = −√3/2 + i/2 = cis 150°; z⁸ = cis 1200° = cis 120° = −1/2 + (√3/2)i.

(z + a)² = −b² with Im z > 0 gives z = −a + bi; the answer is zⁿ as (real, imaginary). ``solve`` uses polar form;
``check`` multiplies z by itself n times."""
import cmath
import math

PARAMS = {'a': math.sqrt(3) / 2, 'b': 0.5, 'n': 8}
ANSWER = (-0.5, math.sqrt(3) / 2)
TOL = 1e-9
VARIANTS = [{'a': 0.5, 'b': math.sqrt(3) / 2, 'n': 5}, {'a': 1, 'b': 1, 'n': 4}, {'a': 0, 'b': 2, 'n': 3}]


def solve(a=math.sqrt(3) / 2, b=0.5, n=8):
    r, phi = cmath.polar(complex(-a, b))
    w = cmath.rect(r ** n, n * phi)
    return (w.real, w.imag)


def check(a=math.sqrt(3) / 2, b=0.5, n=8):
    roots = [complex(-a, s * b) for s in (1, -1)]
    z = next(t for t in roots if t.imag > 0)
    assert abs((z + a) ** 2 + b * b) < 1e-12
    w = 1
    for _ in range(n):
        w *= z
    return (w.real, w.imag)
