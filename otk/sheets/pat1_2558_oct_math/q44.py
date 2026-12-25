"""ข้อ 44 — 5x̄² = 214 − 34, x̄ = 6. The new sum is 90 and 4·16² = 5·214 + 4P − 5·18², so P = 393.5 and P/5 = 78.7.

No real data fit: P cannot be more than Σx² = 214, so the new standard deviation is at most about 8.75. The key follows the
algebra of the printed figures, with the sample formula (n − 1). ``check`` repeats the algebra with deviations from the
mean."""
from fractions import Fraction

PARAMS = {'squares': 214, 'spread': 34, 'sd': 16}
ANSWER = Fraction(787, 10)
VARIANTS = [{'sd': 8}, {'sd': 4}, {'squares': 145, 'spread': 20, 'sd': 6}]


def solve(squares, spread, sd):
    mean2 = Fraction(squares - spread, 5)
    return (4 * sd * sd - 5 * squares + 45 * mean2) / 4 / 5


def check(squares, spread, sd):
    # with dᵢ = xᵢ − x̄ the new deviations are dᵢ + 2dᵢ₊₁: Σ = 5·spread + 4Q, and Σxᵢxᵢ₊₁ = Q + 5x̄²
    q = Fraction(4 * sd * sd - 5 * spread, 4)
    return (q + squares - spread) / 5
