"""ข้อ 14 — y⁽⁴⁾ + 2y‴ − y″ = 0: r²(r² + 2r − 1) = 0, roots 0, 0, −1 ± √2, so
y = c₁ + c₂x + c₃e^{(−1+√2)x} + c₄e^{(−1−√2)x} (the family of buu73248 q11).
"""

import math

from otk.sheets.buu73248_math.q11 import check, solve  # noqa: F401

PARAMS = {"roots": (0, 0, -1 + math.sqrt(2), -1 - math.sqrt(2))}
ANSWER = ((0, -1 - math.sqrt(2), 0.0, "exp"), (0, 0.0, 0.0, "exp"), (0, -1 + math.sqrt(2), 0.0, "exp"), (1, 0.0, 0.0, "exp"))
VARIANTS = [{"roots": (1, 1, 1)}, {"roots": (complex(0, 2), complex(0, 2), -1)}, {"roots": (0, 0, 0, complex(1, 1))}]
