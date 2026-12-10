"""ข้อ 17 — the tank holds 216 m³, the well 90, the fish pond 96 and the pool 105, so the tank holds most (option 1).

Each option is (width, length, depth) in metres. The answer is the option with the largest volume. ``check`` compares in floats."""

from fractions import Fraction

PARAMS = {'options': ((6, 6, 6), (8, 12, 1), (7, 10, '1.5'), (3, 5, 6))}
ANSWER = 1
VARIANTS = [{'options': ((3, 5, 6), (8, 12, 1), (7, 10, '1.5'), (6, 6, 6))}, {'options': ((5, 5, 5), (8, 12, 1), (7, 10, '1.5'), (3, 5, 6))}, {'options': ((6, 6, 6), (8, 12, 3), (7, 10, '1.5'), (3, 5, 6))}]


def solve(options=((6, 6, 6), (8, 12, 1), (7, 10, '1.5'), (3, 5, 6))):
    vols = [Fraction(str(a)) * Fraction(str(b)) * Fraction(str(c)) for a, b, c in options]
    assert vols.count(max(vols)) == 1
    return vols.index(max(vols)) + 1


def check(options=((6, 6, 6), (8, 12, 1), (7, 10, '1.5'), (3, 5, 6))):
    vols = [float(Fraction(str(a))) * float(Fraction(str(b))) * float(Fraction(str(c))) for a, b, c in options]
    best = max(vols)
    hits = [i + 1 for i, v in enumerate(vols) if abs(v - best) < 1e-9]
    return hits[0] if len(hits) == 1 else None
