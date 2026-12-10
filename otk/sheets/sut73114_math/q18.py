"""ข้อ 18 — c สำหรับ y(1) = 1: c = 1. ข้อ 17's family."""

from .q17 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 1.0, "x0": 1.0, "y0": 1.0}
ANSWER = 1.0
VARIANTS = [{"y0": 3.0}, {"x0": 0.5}, {"k": 2.0}]
