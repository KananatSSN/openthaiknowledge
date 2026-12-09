"""ข้อ 14 — y_c จาก (r − 1)(r − 2)³ = 0: c₁eˣ + (c₂ + c₃x + c₄x²)e^{2x} (the family of buu73248 q11)."""

from otk.sheets.buu73248_math.q11 import check, solve  # noqa: F401

PARAMS = {"roots": (1, 2, 2, 2)}
ANSWER = ((0, 1.0, 0.0, "exp"), (0, 2.0, 0.0, "exp"), (1, 2.0, 0.0, "exp"), (2, 2.0, 0.0, "exp"))
VARIANTS = [{"roots": (1, 1, 1)}, {"roots": (complex(0, 2), complex(0, 2), -1)}, {"roots": (0, 0, 0, complex(1, 1))}]
