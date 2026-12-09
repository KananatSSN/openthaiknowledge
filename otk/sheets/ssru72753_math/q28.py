"""ข้อ 10.2 — Z₄ × Z₉/⟨(2, 6)⟩: ∘((2, 6)) = lcm(2, 3) = 6, so the quotient has 36/6 = 6 elements; it is cyclic with 2 generators,
(1, 1) + H and (1, 2) + H (ssru72751 ข้อ 10).

The answer is (order, number of generators).
"""

from otk.sheets.ssru72751_math.q24 import check, solve  # noqa: F401

PARAMS = {"m": 4, "n": 9, "g": (2, 6)}
ANSWER = (6, 2)
VARIANTS = [{"g": (1, 0)}, {"g": (0, 3)}, {"m": 6, "n": 10, "g": (2, 2)}]
NOTE = "The paper asks for the elements and the generators; recorded as the quotient's order and number of generators."
