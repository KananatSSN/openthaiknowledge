"""ข้อ 13 — |z| = 1 gives ก, z + 1/z = 2cos(2π/5) gives ข, and z¹⁰ = cis 4π = 1 gives ค: all three hold.

z = cis(2π/den) and ค is about the n-th roots of 1. ``check`` uses complex numbers."""
import cmath
import math

PARAMS = {'den': 5, 'n': 10}
ANSWER = 'ก, ข, ค'
VARIANTS = [{'n': 8}, {'den': 7, 'n': 14}, {'den': 3, 'n': 5}]


def solve(den=5, n=10):
    return 'ก, ข, ค' if n % den == 0 else 'ก, ข'


def check(den=5, n=10):
    z = cmath.exp(2j * math.pi / den)
    tests = (('ก', abs(z * z.conjugate() - 1)), ('ข', abs((z + 1 / z).imag)), ('ค', abs(z ** n - 1)))
    return ', '.join(k for k, off in tests if off < 1e-9)
