"""ข้อ 16.1 — Z₂₂* (order 10) is cyclic; g generates iff g² ≠ 1 and g⁵ ≠ 1: 7, 13, 17, 19.

The answer is the tuple of generators. ``check`` counts each orbit.
"""

from ._units import generators, orbit, phi, units

PARAMS = {"n": 22}
ANSWER = (7, 13, 17, 19)
VARIANTS = [{"n": 10}, {"n": 14}, {"n": 18}]


def solve(n=22):
    return generators(n)


def check(n=22):
    return tuple(g for g in units(n) if len(orbit(g, n)) == phi(n))
