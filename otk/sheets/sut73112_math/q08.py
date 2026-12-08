"""ข้อ 8 — c สำหรับ y(1) = −1/2: −1/(−1/2) − 0 = 2. ข้อ 7's family."""

from . import q07

PARAMS = {"a": 1.0, "x0": 1.0, "y0": -0.5}
ANSWER = 2.0
VARIANTS = [{"y0": -1.0}, {"x0": 1.5}, {"a": 3.0}]
TOL = q07.TOL
solve = q07.solve
check = q07.check
