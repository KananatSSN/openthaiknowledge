"""ข้อ 7 — the maximal ideals of Z₁₄ × Z₅: ⟨2⟩ × Z₅, ⟨7⟩ × Z₅ and Z₁₄ × {0} (ssru72746 ข้อ 15)."""

from otk.sheets.ssru72746_math.q21 import check, solve  # noqa: F401

PARAMS = {"m": 14, "n": 5}
ANSWER = ((1, 5), (2, 1), (7, 1))
VARIANTS = [{"m": 2, "n": 9}, {"m": 6, "n": 5}, {"m": 4, "n": 9}]
NOTE = "The item asks for the maximal ideals via the ideal lattice; recorded as the maximal ideals, as (d₁, d₂) for d₁Z₁₄ × d₂Z₅."
