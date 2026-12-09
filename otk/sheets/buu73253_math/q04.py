"""ข้อ 4 — เขียน f ด้วย u_c(t): f = 1 (t < 2), eᵗ + 5 (2 ≤ t < 15), 0 (t ≥ 15) is 1 + (eᵗ + 4)u₂(t) − (eᵗ + 5)u₁₅(t).

On the basis (1, eᵗ) the answer is ((0, (1, 0)), (2, (4, 1)), (15, (−5, −1))). Solver and check are buu73254 q06's.
"""

from otk.sheets.buu73254_math.q06 import TOL, check, solve  # noqa: F401

PARAMS = {"pieces": ((1.0, 0.0), (5.0, 1.0), (0.0, 0.0)), "breaks": (2.0, 15.0)}
ANSWER = ((0.0, (1.0, 0.0)), (2.0, (4.0, 1.0)), (15.0, (-5.0, -1.0)))
VARIANTS = [{"breaks": (1.0, 3.0)}, {"pieces": ((2.0, 0.0), (1.0, 1.0), (-1.0, 0.0))}, {"pieces": ((0.0, 1.0), (3.0, 0.0), (0.0, 2.0))}]
