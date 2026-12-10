"""ข้อ 1 — y″ − 18y′ + 81y = 0: the double root 9 gives y = (c₁ + c₂x)e^{9x} (buu73239 ข้อ 2)."""

from otk.sheets.buu73239_math.q02 import TOL, check, solve  # noqa: F401

PARAMS = {"c": (1.0, -18.0, 81.0)}
ANSWER = ((0.0, 9.0, 0.0), (1.0, 9.0, 0.0))
VARIANTS = [{"c": (1.0, -3.0, 2.0)}, {"c": (1.0, 2.0, 1.0)}, {"c": (2.0, 0.0, 8.0)}]
