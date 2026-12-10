"""ข้อ 16 — the maximal ideals of Z₃ × Z₈: Z₃ × ⟨2⟩ and {0} × Z₈ (ssru72746 ข้อ 15)."""

from otk.sheets.ssru72746_math.q21 import check, solve  # noqa: F401

PARAMS = {"m": 3, "n": 8}
ANSWER = ((1, 2), (3, 1))
VARIANTS = [{"m": 2, "n": 9}, {"m": 6, "n": 5}, {"m": 4, "n": 9}]
NOTE = "The item also asks for the ideal lattice; recorded as the maximal ideals only, as (d₁, d₂) for d₁Z₃ × d₂Z₈."
