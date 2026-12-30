"""ข้อ 16 — 3/5, 1/3 and 5/7 are left. The answer is the option number.

``check`` compares in 105ths; c lists the parts cut off (red, blue, white)."""
from fractions import Fraction

PARAMS = {'c': ((2, 5), (2, 3), (2, 7))}
ANSWER = 4
VARIANTS = [{'c': ((2, 5), (2, 5), (2, 5))}]


def solve(c=((2, 5), (2, 3), (2, 7))):
    red, blue, white = (1 - Fraction(a, b) for a, b in c)
    true = [blue > max(red, white), blue > red, red < min(blue, white), white > max(red, blue), red == blue == white]
    return true.index(True) + 1 if sum(true) == 1 else None


def check(c=((2, 5), (2, 3), (2, 7))):
    red, blue, white = (105 - 105 // b * a for a, b in c)
    fit = [k for k, ok in enumerate((blue > red and blue > white, blue > red, red < blue and red < white, white > red and white > blue, red == blue and blue == white), 1) if ok]
    return fit[0] if len(fit) == 1 else None

