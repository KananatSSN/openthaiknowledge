"""ข้อ 22 — เวกเตอร์ที่ตั้งฉากกับ L₂ (ทิศ ⟨1, 3, −1⟩): only ⟨0, 1, 3⟩ (option 2) has zero dot product.

The key prints ⟨1, 3, −1⟩, which is L₂'s own direction (parallel, not perpendicular). The answer is the tuple of
perpendicular options: (2,). ``solve`` takes dot products; ``check`` uses Pythagoras.
"""

from ._perp import perpendicular, perpendicular_numeric

PARAMS = {"point": (9.0, 5.0, -4.0), "direction": (1.0, 3.0, -1.0)}
ANSWER = (2,)
VARIANTS = [{"direction": (2.0, -1.0, -2.0)}, {"point": (0.0, 0.0, 0.0)}, {"direction": (3.0, 0.0, 1.0)}]
NOTE = ("The key's ⟨1, 3, −1⟩ is L₂'s direction vector, parallel to L₂; the only option perpendicular to it is "
        "⟨0, 1, 3⟩ (option 2).")


def solve(point=(9.0, 5.0, -4.0), direction=(1.0, 3.0, -1.0)):
    return perpendicular(direction)


def check(point=(9.0, 5.0, -4.0), direction=(1.0, 3.0, -1.0)):
    return perpendicular_numeric(point, direction)
