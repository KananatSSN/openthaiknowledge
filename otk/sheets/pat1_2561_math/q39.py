"""ข้อ 39 — every term from the third on is (a + b)/2, so the ten terms add to 5(a + b) = 30/8 and
a + 2b + 7(a + b)/2 = 31/8. Then a = 1/4, b = 1/2 and (4 + 2)² = 36.

``check`` searches a, b on a grid of eighths and builds the sequence from its definition."""
from fractions import Fraction

PARAMS = {'weighted': Fraction(31, 8), 'total': Fraction(30, 8)}
ANSWER = 36
VARIANTS = [{'weighted': Fraction(5, 2), 'total': Fraction(5, 2)}, {'weighted': Fraction(47, 16), 'total': Fraction(25, 8)},
            {'weighted': Fraction(29, 4), 'total': Fraction(15, 2)}]


def solve(weighted, total):
    s = Fraction(total) / 5
    b = weighted - Fraction(7, 2) * s - s
    a = s - b
    return (1 / a + 1 / b) ** 2 if a > 0 and b > 0 else None


def check(weighted, total):
    found = []
    for p in range(1, 25):
        for q in range(1, 25):
            seq = [Fraction(p, 8), Fraction(q, 8)]
            while len(seq) < 10:
                seq.append(sum(seq) / len(seq))
            if sum(seq) == total and sum((i + 1) * seq[i] for i in range(4)) == weighted:
                found.append((1 / seq[0] + 1 / seq[1]) ** 2)
    return found[0] if len(found) == 1 else None
