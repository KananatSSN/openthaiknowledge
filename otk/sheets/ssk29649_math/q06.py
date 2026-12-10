"""ข้อ 1.6 — per bar: 238/12 = 19.83, 39.50/2 = 19.75, 78.75/4 = 19.69, 59/3 = 19.67: shop D is cheapest.

The answer is the shop. Prices are (bars, satang). ``check`` prices a dozen."""

from fractions import Fraction

PARAMS = {'shops': ((12, 23800), (2, 3950), (4, 7875), (3, 5900))}
ANSWER = 4
VARIANTS = [{'shops': ((12, 23500), (2, 3950), (4, 7875), (3, 5900))}, {'shops': ((12, 23800), (2, 3900))}, {'shops': ((4, 7800), (3, 5900))}]


def solve(shops=((12, 23800), (2, 3950), (4, 7875), (3, 5900))):
    unit = [Fraction(p, n) for n, p in shops]
    return unit.index(min(unit)) + 1


def check(shops=((12, 23800), (2, 3950), (4, 7875), (3, 5900))):
    dozen = [12 / n * p for n, p in shops]
    return dozen.index(min(dozen)) + 1
