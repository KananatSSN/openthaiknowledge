"""ข้อ 5.1 — the maximal ideals of Z₈ × Z₉: 2Z₈ × Z₉ and Z₈ × 3Z₉ (ssru72746 ข้อ 15)."""

from otk.sheets.ssru72746_math.q21 import check, solve  # noqa: F401

PARAMS = {"m": 8, "n": 9}
ANSWER = ((1, 3), (2, 1))
VARIANTS = [{"m": 2, "n": 9}, {"m": 6, "n": 5}, {"m": 4, "n": 9}]
NOTE = "The item also asks for the ideal lattice; recorded as the maximal ideals only, as (d₁, d₂) for d₁Z₈ × d₂Z₉."
