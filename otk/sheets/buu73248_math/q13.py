"""ข้อ 13 — y_c จาก (r + 1)²(r − 2i)(r + 2i) = 0: (C₁ + C₂x)e^{−x} + C₃cos 2x + C₄sin 2x (the family of ข้อ 11)."""

from .q11 import check, solve  # noqa: F401

PARAMS = {"roots": (-1, -1, complex(0, 2))}
ANSWER = ((0, -1.0, 0.0, "exp"), (0, 0.0, 2.0, "cos"), (0, 0.0, 2.0, "sin"), (1, -1.0, 0.0, "exp"))
VARIANTS = [{"roots": (1, 1, 1)}, {"roots": (complex(0, 2), complex(0, 2), -1)}, {"roots": (0, 0, 0, complex(1, 1))}]
