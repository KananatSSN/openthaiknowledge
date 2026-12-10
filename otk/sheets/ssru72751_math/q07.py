"""ข้อ 3.1 — (a, b) ∗ (c, d) = (c + ad, bd) on R × R* is a group: identity (0, 1), (a, b)⁻¹ = (−a/b, 1/b) (ssru72745 ข้อ 13)."""

from otk.sheets.ssru72745_math.q17 import NOTE, TOL, check, solve  # noqa: F401

PARAMS = {"p": (2.0, 5.0)}
ANSWER = ((0.0, 1.0), (-0.4, 0.2))
VARIANTS = [{"p": (1.0, -1.0)}, {"p": (-3.0, 0.5)}, {"p": (0.0, 4.0)}]
