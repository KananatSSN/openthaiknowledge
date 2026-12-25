"""ข้อ 20 — the roots are 0 and the 2557 numbers with z²⁵⁵⁷ = 1: A = 2558. Only 1 is real among these, so B = −1: 2559.

``n`` is the 2556. ``check`` builds the roots and adds them."""
import cmath
import math

PARAMS = {'n': 2556}
ANSWER = 2559
TOL = 1e-6
VARIANTS = [{'n': 3}, {'n': 4}, {'n': 101}]


def solve(n):
    return n + 2 + (1 if n % 2 == 0 else 0)


def check(n):
    roots = [0] + [z for z in (cmath.exp(2j * math.pi * k / (n + 1)) for k in range(n + 1)) if abs(z ** n - z.conjugate()) < 1e-7]
    total = sum(z for z in roots if abs(complex(z).imag) > 1e-9)
    assert abs(total.imag) < 1e-6
    return len(roots) - total.real
