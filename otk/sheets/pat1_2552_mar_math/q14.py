"""ข้อ 14 — A = [−1, 1] and B = (−√2, √2), so c² runs over (1, 2).

The circle is y² = ``r2`` − x². The answer is the two ends. ``check`` tests c² in hundredths."""
from fractions import Fraction

PARAMS = {'r2': 1}
ANSWER = (1, 2)
VARIANTS = [{'r2': 2}, {'r2': 5}, {'r2': Fraction(3, 2)}]


def solve(r2):
    # a²x² = 1 + x² has no solution for a² ≤ 1; the line cuts the circle twice for b² < 2r²
    return 1, 2 * r2


def check(r2):
    step = Fraction(1, 100)
    inside = []
    for k in range(0, 1501):
        u = k * step
        meets = u != 1 and 1 / (u - 1) > 0                # x² = 1/(a² − 1)
        twice = 4 * u - 8 * (u - r2) > 0                  # 2x² + 2bx + b² − r² = 0
        if twice and meets:
            inside.append(u)
    assert len(inside) == (inside[-1] - inside[0]) / step + 1
    return inside[0] - step, inside[-1] + step
