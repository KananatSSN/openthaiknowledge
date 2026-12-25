"""ข้อ 15 — zⁿ⁻¹(z − 1) = 1 with |z| = 1 needs |z − 1| = 1, so z is at ±60° and 60°(n − 1) + 120° is a whole turn: n = 6m + 5.

``ns`` are the exponents. The answer lists the choices that fit. ``check`` puts numbers of size 1 in."""
import cmath
import math

PARAMS = {'ns': (2014, 2557, 2015, 2558)}
ANSWER = (3,)
VARIANTS = [{'ns': (5, 6, 7, 11)}, {'ns': (17, 18, 19, 20)}, {'ns': (1, 2, 3, 4)}]


def solve(ns):
    return tuple(i for i, n in enumerate(ns, 1) if n % 6 == 5)


def check(ns):
    # |z − 1| = 1 leaves two points; the rest of the circle is ruled out by size
    ring = [cmath.exp(1j * math.radians(d)) for d in range(360)]
    ring = [z for z in ring if abs(abs(z - 1) - 1) < 1e-9]
    return tuple(i for i, n in enumerate(ns, 1) if any(abs(z ** n - z ** (n - 1) - 1) < 1e-6 for z in ring))
