"""ข้อ 6 — y′ − 3xy = y² + ln x, y(0) = −1: y² makes it ไม่เชิงเส้น; IVP. Terms at x = 0.5. The answer is
(linear, problem type) (``_class``).
"""

from ._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((1,), 1),)), (-1.5, (((0,), 1),)), (-1.0, (((0,), 2),)), (0.693, ())), "conditions": ((0.0, 0),)}
ANSWER = (False, "IVP")
VARIANTS = [{"terms": ((1.0, (((1,), 1),)), (-1.5, (((0,), 1),)))}, {"conditions": ((0.0, 0), (2.0, 0))}, {"terms": ((1.0, (((1,), 1), ((0,), 1))),)}]


def solve(terms, conditions):
    """conditions: (point, derivative order) pairs; all at one point is an IVP."""
    points = [p for p, _ in conditions]
    return (describe(terms)[3], "IVP" if all(p == points[0] for p in points) else "BVP")


def check(terms, conditions):
    return (describe_numeric(terms)[3], "IVP" if len({p for p, _ in conditions}) == 1 else "BVP")
