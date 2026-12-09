"""ข้อ 11 — y‴ − 4y″ + 4y′ = 0: r(r − 2)² = 0, y = c₁ + (c₂ + c₃x)e^{2x} (the family of buu73248 q11; roots 0, 2, 2)."""

from otk.sheets.buu73248_math.q11 import check, solve  # noqa: F401

PARAMS = {"roots": (0, 2, 2)}
ANSWER = ((0, 0.0, 0.0, "exp"), (0, 2.0, 0.0, "exp"), (1, 2.0, 0.0, "exp"))
VARIANTS = [{"roots": (1, 1, 1)}, {"roots": (complex(0, 2), complex(0, 2), -1)}, {"roots": (0, 0, 0, complex(1, 1))}]
