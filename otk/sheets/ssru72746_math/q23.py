"""ข้อ 16.2 — 2 + √−3 in Z[√−3]: N = 4 + 3 = 7 is prime, so in any factorization one factor has norm 1 (a unit): irreducible.

A "show that" item; the answer records the verdict. ``solve`` looks for a divisor of intermediate norm (``_quad``); ``check``
searches products of two non-units in a box.
"""

from ._quad import box, mul, norm, proper_factor

PARAMS = {"x": (2, 1), "d": 3}
ANSWER = "irreducible"
VARIANTS = [{"x": (4, 0)}, {"x": (5, 0)}, {"x": (1, 1)}]
NOTE = "A 'show that' item; recorded as the verdict."


def solve(x=(2, 1), d=3):
    return "reducible" if proper_factor(x, d) else "irreducible"


def check(x=(2, 1), d=3):
    els = [y for y in box(8) if norm(y, d) > 1]
    return "reducible" if any(mul(y, z, d) == tuple(x) for y in els for z in els) else "irreducible"
