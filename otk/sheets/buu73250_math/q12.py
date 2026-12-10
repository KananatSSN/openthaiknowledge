"""ข้อ 12 — รากของสมการลักษณะเฉพาะ 0, 3, 4, 4, 1 ± 2i, 4 ± 5i, 4 ± 5i (the family of buu73248 q11)."""

from otk.sheets.buu73248_math.q11 import check, solve  # noqa: F401

PARAMS = {"roots": (0, 3, 4, 4, complex(1, 2), complex(4, 5), complex(4, 5))}
ANSWER = ((0, 0.0, 0.0, "exp"), (0, 1.0, 2.0, "cos"), (0, 1.0, 2.0, "sin"), (0, 3.0, 0.0, "exp"), (0, 4.0, 0.0, "exp"),
          (0, 4.0, 5.0, "cos"), (0, 4.0, 5.0, "sin"), (1, 4.0, 0.0, "exp"), (1, 4.0, 5.0, "cos"), (1, 4.0, 5.0, "sin"))
VARIANTS = [{"roots": (1, 1, 1)}, {"roots": (complex(0, 2), complex(0, 2), -1)}, {"roots": (0, 0, 0, complex(1, 1))}]
