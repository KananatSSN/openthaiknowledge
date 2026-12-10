"""ข้อ 32 — a_4 ของ ln(1 + 2x) = (−1)^{4+1}2^4/4 = -4.0 (ข้อ 31's family)."""

from .q31 import TOL, check, solve  # noqa: F401

PARAMS = {"k": 2.0, "n": 4}
ANSWER = -4.0
VARIANTS = [{"n": 2}, {"k": 3.0}, {"k": -1.0, "n": 5}]
