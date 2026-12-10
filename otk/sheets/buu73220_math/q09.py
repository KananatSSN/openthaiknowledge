"""ข้อ 9 — พื้นที่ระหว่าง y = x + 6 กับ y = x²: they meet at x = −2, 3, area (Δx)³/6 = 125/6 (the family of buu73214 q13)."""

from otk.sheets.buu73214_math.q13 import TOL, check, solve  # noqa: F401

PARAMS = {"m": 1.0, "c": 6.0, "d": 0.0}
ANSWER = 125 / 6
VARIANTS = [{"m": 0.0}, {"c": 2.0}, {"m": -2.0, "d": 1.0}]
