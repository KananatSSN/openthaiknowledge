"""ข้อ 6 — g₄(x) − g₃(x) ในลำดับ dz dy dx สำหรับบริเวณในข้อ 5: 2√(1 − x²).

Same region as ข้อ 5 with the outer variable x: −√(R²−x²) ≤ y ≤ √(R²−x²), so the answer
is (2, "x"). ``solve``/``check`` are ข้อ 5's.
"""

from . import q05

PARAMS = {"R": 1.0, "order": "dz dy dx"}
ANSWER = (2.0, "x")
VARIANTS = [{"R": 2.0}, {"order": "dz dx dy"}, {"R": 0.5}]
TOL = q05.TOL
solve = q05.solve
check = q05.check
