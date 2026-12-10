"""ข้อ 7 — y″ + y² = sin x, y(0) = 2, y′(1) = 1: y² makes it ไม่เชิงเส้น; conditions at two points: BVP.
The answer is (linear, problem type) (``_class``).
"""

from ._class import describe, describe_numeric

PARAMS = {"terms": ((1.0, (((2,), 1),)), (1.0, (((0,), 2),)), (-0.479, ())), "conditions": ((0.0, 0), (1.0, 1))}
ANSWER = (False, "BVP")
VARIANTS = [{"terms": ((1.0, (((2,), 1),)), (1.0, (((0,), 1),)))}, {"conditions": ((0.0, 0), (0.0, 1))}, {"terms": ((1.0, (((2,), 3),)),), "conditions": ((0.0, 0), (5.0, 0))}]


def solve(terms, conditions):
    """conditions: (point, derivative order) pairs; all at one point is an IVP."""
    points = [p for p, _ in conditions]
    return (describe(terms)[3], "IVP" if all(p == points[0] for p in points) else "BVP")


def check(terms, conditions):
    return (describe_numeric(terms)[3], "IVP" if len({p for p, _ in conditions}) == 1 else "BVP")
