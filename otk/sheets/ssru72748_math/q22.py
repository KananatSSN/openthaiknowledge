"""ข้อ 15 — the maximal ideals of Z₄ × Z₉: ⟨2⟩ × Z₉ and Z₄ × ⟨3⟩ (ssru72746 ข้อ 15)."""

from otk.sheets.ssru72746_math.q21 import check, solve  # noqa: F401

PARAMS = {"m": 4, "n": 9}
ANSWER = ((1, 3), (2, 1))
VARIANTS = [{"m": 2, "n": 9}, {"m": 6, "n": 5}, {"m": 3, "n": 8}]
NOTE = "The item also asks for the ideal lattice (nine ideals); recorded as the maximal ideals only, as (d₁, d₂) for d₁Z₄ × d₂Z₉."
