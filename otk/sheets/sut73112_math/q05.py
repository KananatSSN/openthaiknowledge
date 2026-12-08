"""ข้อ 5 — ชนิดของสมการ x²y′ − xy = y² (y′ = y/x + (y/x)²): homogeneous. ข้อ 1's family with b = 0, c = 1."""

from . import q01

PARAMS = {"b": 0.0, "c": 1.0}
ANSWER = "homogeneous"
VARIANTS = [{"c": 2.0}, {"c": 0.0}, {"b": 1.0}]
solve = q01.solve
check = q01.check
