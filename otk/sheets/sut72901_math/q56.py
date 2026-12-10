"""ข้อ 56 — ระนาบสัมผัสที่ (0, 0, 0): the plane through the point with normal ∇f(0, 0, 0) = ⟨0, 0, 1⟩ is z = 0 (option 3).

Note f(0, 0, 0) = 1, so the origin is not on the surface f = 0 as printed; the key's z = 0 is the plane through the
origin normal to ∇f there (the tangent plane of the level surface f = 1). The answer is (normal, right side) =
((0, 0, 1), 0). ``check`` uses ข้อ 55's numeric gradient.
"""

from . import q55

PARAMS = {"p": (0.0, 0.0, 0.0)}
ANSWER = ((0.0, 0.0, 1.0), 0.0)
VARIANTS = [{"p": (1.0, 0.5, 0.2)}, {"p": (0.3, -1.0, 1.0)}, {"p": (2.0, 2.0, -1.0)}]
TOL = 1e-6
NOTE = ("f(0, 0, 0) = 1, so the origin is not on f = 0 as printed; the key's z = 0 is the plane through the origin "
        "normal to ∇f there (tangent to the level surface f = 1).")


def solve(p=(0.0, 0.0, 0.0)):
    g = q55.solve(p)
    return (g, sum(a * b for a, b in zip(g, p)))


def check(p=(0.0, 0.0, 0.0)):
    g = q55.check(p)
    return (g, sum(a * b for a, b in zip(g, p)))
