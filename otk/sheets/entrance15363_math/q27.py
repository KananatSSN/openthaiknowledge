"""ข้อ 27 — f′ = x² + x (zero at −1), so the minimum is at 0; f = x³/3 + x²/2 + 1/3.

``check`` adds f′ up from −1 to the next zero."""
from fractions import Fraction as F

PARAMS = {'top': F(1, 2)}
ANSWER = F(1, 3)
VARIANTS = [{'top': 2}, {'top': 0}]


def solve(top=F(1, 2)):
    d = top - (F(-1, 3) + F(1, 2))
    return F(d)


def check(top=F(1, 2)):
    def slope(x):
        return x * x + x - (1 - 1)      # f″ = 2x + 1 and f′(−1) = 0
    end = next(F(i, 4) for i in range(-3, 40) if slope(F(i, 4)) == 0)
    return top + (end + 1) / 6 * (slope(-1) + 4 * slope((end - 1) / 2) + slope(end))
