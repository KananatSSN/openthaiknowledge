"""ข้อ 17 — With the edges a, b, c: a + b + c = x/4 and a² + b² + c² = y², so the surface is x²/16 − y² = (x² − 16y²)/16.

None of the printed options is equal to it (the last has 32 in place of 16). ``check`` finds the numbers in the formula from several boxes; parts
= 2 asks for half of the surface."""
from fractions import Fraction

PARAMS = {'parts': 1}
ANSWER = '(x² − 16y²)/16'
VARIANTS = [{'parts': 2}]


def solve(parts=1):
    # half of the surface is the printed option
    return f'(x² − 16y²)/{16 * parts}'


def check(parts=1):
    found = None
    for a, b, c in ((1, 2, 3), (2, 2, 5), (4, 1, 7), (3, 3, 3)):
        x, y2 = 4 * (a + b + c), a * a + b * b + c * c
        area = Fraction(2 * (a * b + b * c + c * a), parts)
        fits = {(m, d) for m in (2, 4, 16) for d in (16, 32, 64) if Fraction(x * x - m * y2, d) == area}
        found = fits if found is None else found & fits
    (m, d), = found
    return f'(x² − {m}y²)/{d}'
