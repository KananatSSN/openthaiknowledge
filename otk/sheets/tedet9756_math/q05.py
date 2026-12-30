"""ข้อ 5 — A = 3x³y² and B = 2xy². The answer is the option number.

``check`` puts numbers for x and y; o lists the options as (twice the factor, power of x, power of y)."""
from fractions import Fraction

PARAMS = {'o': ((3.5, 6, 3), (4.5, 6, 3), (9, 5, 3), (7, 5, 2), (9, 5, 2))}
ANSWER = 5
VARIANTS = [{'o': ((3.5, 6, 3), (9, 5, 2), (9, 5, 3), (7, 5, 2), (4.5, 6, 3))}]


def solve(o=((3.5, 6, 3), (4.5, 6, 3), (9, 5, 3), (7, 5, 2), (9, 5, 2))):
    # A = 27/9 · x^(5−2) y², B = 72/36 · x y^(4−2)
    return o.index((2 * 3 ** 2 / 2, 2 * 3 - 1, 2 * 2 - 2)) + 1


def check(o=((3.5, 6, 3), (4.5, 6, 3), (9, 5, 3), (7, 5, 2), (9, 5, 2))):
    ok = []
    for k, (f, m, n) in enumerate(o, 1):
        if all(Fraction(27 * x ** 5 * y ** 2, 9 * x * x) ** 2 / Fraction(72 * x * y ** 4, 36 * y * y) == Fraction(f) / 2 * x ** m * y ** n for x in (1, 2, 3) for y in (1, 2, 5)):
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

