"""ข้อ 9 — Σ (a + (−1)ᵏ)ᵏ diverges for every a: one of |a + 1|, |a − 1| is ≥ 1, so the terms do not tend to 0 (ssru72762 ข้อ 9 with q = 0)."""

from otk.sheets.ssru72762_math.q11 import check, solve  # noqa: F401

PARAMS = {"a": 0.0, "q": 0.0}
ANSWER = "diverges"
VARIANTS = [{"a": 0.5}, {"a": -3.0}, {"a": 2.0, "q": 1.0}]
NOTE = "The answer holds for every a; recorded for a = 0 (the variants change a, and one adds the 1/k of the final 2/2567)."
