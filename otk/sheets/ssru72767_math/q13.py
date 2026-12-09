"""ข้อ 10 — Σ (−1)ᵏ ln(1 + 1/k) is conditionally convergent: the terms decrease to 0 (Leibniz), but Σ ln(1 + 1/k) = ln(n + 1) → ∞
(ssru72762 ข้อ 10 with p = 1)."""

from otk.sheets.ssru72762_math.q12 import check, solve  # noqa: F401

PARAMS = {"p": 1.0}
ANSWER = "conditionally convergent"
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 0.0}]
NOTE = "A proof; recorded as the classification."
