"""ข้อ 42 — the fraction is (2n + 1)/(2(n − 1)) = 231/228, so 456n + 228 = 462n − 462 and n = 115.

``ratio`` is the 231/228. ``check`` adds both sums term by term."""
from fractions import Fraction

PARAMS = {'ratio': Fraction(231, 228)}
ANSWER = 115
VARIANTS = [{'ratio': Fraction(21, 18)}, {'ratio': Fraction(3, 2)}, {'ratio': Fraction(5, 2)}]


def solve(ratio):
    return (1 + 2 * ratio) / (2 * ratio - 2)


def check(ratio):
    top, bottom = 1, 0
    for n in range(2, 1000):
        top += n * n
        bottom += (n - 1) * n
        if top * ratio.denominator == bottom * ratio.numerator:
            return n
    return None
