"""ข้อ 21 — เวกเตอร์ที่ตั้งฉากกับ L₁ (ทิศ ⟨2, −1, −2⟩): ⟨1, 2, 0⟩ (option 3). The answer is the tuple of perpendicular options.

``solve`` takes dot products; ``check`` uses Pythagoras on the triangle the vectors span.
"""

from ._perp import perpendicular, perpendicular_numeric

PARAMS = {"point": (1.0, 2.0, 4.0), "direction": (2.0, -1.0, -2.0)}
ANSWER = (3,)
VARIANTS = [{"direction": (1.0, 3.0, -1.0)}, {"point": (0.0, 0.0, 0.0)}, {"direction": (3.0, 0.0, 1.0)}]


def solve(point=(1.0, 2.0, 4.0), direction=(2.0, -1.0, -2.0)):
    return perpendicular(direction)


def check(point=(1.0, 2.0, 4.0), direction=(2.0, -1.0, -2.0)):
    return perpendicular_numeric(point, direction)
