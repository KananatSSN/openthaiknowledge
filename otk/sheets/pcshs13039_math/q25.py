"""ข้อ 2.10 — BC = 6, ∠DBC = 30° and ∠ABD = 60°; D on AC gives BD = 24/(2√3 + 3) = 8(2√3 − 3): a + b = 11.

The answer is a + b. ``ab`` and ``ac2`` are AB and AC². ``solve`` rationalises; ``check`` intersects in coordinates and searches a, b."""

from fractions import Fraction

PARAMS = {'ab': 4, 'ac2': 52}
ANSWER = 11
VARIANTS = [{'ab': 2, 'ac2': 13}, {'ab': 8, 'ac2': 208}, {'ab': 12, 'ac2': 468}]


def solve(ab=4, ac2=52):
    import math
    bc = math.isqrt(ac2 - ab * ab)
    assert bc * bc == ac2 - ab * ab
    # BD (√3/(2·bc) + 1/(2·ab)) = 1 -> BD = 2·ab·bc/(√3·ab + bc)
    # = 2·ab·bc(√3·ab − bc)/(3ab² − bc²) ; with bc = 1.5 ab: = a(2√3 − b)
    num = Fraction(2 * ab * bc, 3 * ab * ab - bc * bc)
    a = num * ab / 2
    b = Fraction(bc * 2, ab)
    assert a.denominator == 1 and b.denominator == 1
    return int(a + b)


def check(ab=4, ac2=52):
    import math
    bc = math.sqrt(ac2 - ab * ab)
    t = 1 / (math.cos(math.radians(30)) / bc + math.sin(math.radians(30)) / ab)
    for a in range(1, 200):
        for b in range(1, 20):
            if abs(a * (2 * math.sqrt(3) - b) - t) < 1e-9:
                return a + b
    return None
