"""ข้อ 4 — y′ = y″(1 − x − y), y(0) = 1, y′(0) = 2: the term y·y″ makes it ไม่เชิงเส้น; both conditions at x = 0: IVP.
Terms are written at a sample point x = 0.5 (so x-coefficients are numbers). The answer is (linear, problem type) (``_class``).
"""

from ._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((1,), 1),)), (-0.5, (((2,), 1),)), (1.0, (((0,), 1), ((2,), 1)))), "conditions": ((0.0, 0), (0.0, 1))}
ANSWER = (False, "IVP")
VARIANTS = [{"terms": ((1.0, (((1,), 1),)), (-0.5, (((2,), 1),)))}, {"conditions": ((0.0, 0), (1.0, 1))}, {"terms": ((1.0, (((1,), 2),)),), "conditions": ((2.0, 0),)}]


def solve(terms, conditions):
    """conditions: (point, derivative order) pairs; all at one point is an IVP."""
    points = [p for p, _ in conditions]
    return (describe(terms)[3], "IVP" if all(p == points[0] for p in points) else "BVP")


def check(terms, conditions):
    return (describe_numeric(terms)[3], "IVP" if len({p for p, _ in conditions}) == 1 else "BVP")
