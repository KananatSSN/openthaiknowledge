"""ข้อ 47 — dy/dx ของ y = √(16 − xy) ที่ (6, 2) (on the curve): −2/(4 + 6) = −1/5 (ข้อ 46's family)."""

from .q46 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 16.0, "x0": 6.0, "y0": 2.0}
ANSWER = -0.2
VARIANTS = [{"x0": 0.0, "y0": 4.0}, {"k": 25.0, "x0": 0.0, "y0": 5.0}, {"k": 12.0, "x0": 4.0}]
