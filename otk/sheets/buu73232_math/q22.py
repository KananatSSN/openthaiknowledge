"""ข้อ 22 — กล่องเปิดจากแผ่น 16 × 30 cm ตัดมุมจัตุรัสด้าน x: V = x(16 − 2x)(30 − 2x), V′ = 0 at x = 10/3 (x = 12 is rejected:
16 − 2x must be positive).

The answer is 10/3 (buu73219 ข้อ 27 with a = 16, b = 30).
"""

from otk.sheets.buu73219_math.q27 import TOL, check, solve  # noqa: F401

PARAMS = {"a": 16.0, "b": 30.0}
ANSWER = 10 / 3
VARIANTS = [{"a": 8.0}, {"b": 20.0}, {"a": 10.0, "b": 10.0}]
