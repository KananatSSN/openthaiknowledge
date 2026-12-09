"""ข้อ 5 — y′ = (x³ + 2)y + tan x, y(1) = 2: เชิงเส้น (y and y′ to the first power, coefficients in x only); one condition: IVP.
Terms at x = 0.5. The answer is (linear, problem type) (``_class``).
"""

from ._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((1,), 1),)), (-2.125, (((0,), 1),)), (-0.546, ())), "conditions": ((1.0, 0),)}
ANSWER = (True, "IVP")
VARIANTS = [{"terms": ((1.0, (((1,), 1),)), (-2.125, (((0,), 2),)))}, {"conditions": ((1.0, 0), (3.0, 0))}, {"terms": ((1.0, (((2,), 1),)), (1.0, (((0,), 1),)))}]


def solve(terms, conditions):
    """conditions: (point, derivative order) pairs; all at one point is an IVP."""
    points = [p for p, _ in conditions]
    return (describe(terms)[3], "IVP" if all(p == points[0] for p in points) else "BVP")


def check(terms, conditions):
    return (describe_numeric(terms)[3], "IVP" if len({p for p, _ in conditions}) == 1 else "BVP")
