"""ข้อ 15 — rectangle ABCD with AB = 24, BC = 7 (the figure's lengths): BD = √(24² + 7²) = 25.

The answer is BD. ``check`` places the rectangle in coordinates."""

PARAMS = {'ab': 24, 'bc': 7}
ANSWER = 25.0
VARIANTS = [{'ab': 12, 'bc': 5}, {'ab': 15, 'bc': 8}, {'ab': 40, 'bc': 9}]
TOL = 1e-9
NOTE = "The text says AB = 7, BC = 5, but the figure labels AB = 24, BC = 7; the figure's values give the printed choice 25."


def solve(ab=24, bc=7):
    return (ab * ab + bc * bc) ** 0.5


def check(ab=24, bc=7):
    import math
    B, D = (0.0, 0.0), (float(ab), float(bc))
    return math.dist(B, D)
