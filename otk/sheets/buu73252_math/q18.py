"""ข้อ 18 — รากสมการลักษณะเฉพาะอันดับ 9: −1, 3, 4, 4, 4, ±2i (สองครั้ง): y = c₁e^{−x} + c₂e^{3x} + (c₃ + c₄x + c₅x²)e^{4x}
+ (c₆ + c₇x)cos 2x + (c₈ + c₉x)sin 2x (the family of buu73248 q11; the pair 2i, −2i is listed once per occurrence).
"""

from otk.sheets.buu73248_math.q11 import check, solve  # noqa: F401

PARAMS = {"roots": (-1, 3, 4, 4, 4, complex(0, 2), complex(0, 2))}
ANSWER = ((0, -1.0, 0.0, "exp"), (0, 0.0, 2.0, "cos"), (0, 0.0, 2.0, "sin"), (0, 3.0, 0.0, "exp"), (0, 4.0, 0.0, "exp"),
          (1, 0.0, 2.0, "cos"), (1, 0.0, 2.0, "sin"), (1, 4.0, 0.0, "exp"), (2, 4.0, 0.0, "exp"))
VARIANTS = [{"roots": (1, 1, 1)}, {"roots": (complex(0, 2), complex(0, 2), -1)}, {"roots": (0, 0, 0, complex(1, 1))}]
