"""ข้อ 33 — a_8 ของ ln(1 + 2x) = (−1)^{8+1}2^8/8 = -32.0 (ข้อ 31's family)."""

from .q31 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 2.0, "n": 8}
ANSWER = -32.0
VARIANTS = [{"n": 2}, {"k": 3.0}, {"k": -1.0, "n": 5}]
