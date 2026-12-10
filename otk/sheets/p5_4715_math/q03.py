"""ข้อ 3 — 12 rhombuses of perimeter 8 ft (side 2 ft) joined in a row share 11 slanted sides, so the banner's perimeter is 12·8 − 2·11·2 = 52 ft (option 4).

The answer is the perimeter of n rhombuses of perimeter P joined side to side in a row. ``check`` lists every side of every rhombus and keeps only the sides used once."""

from fractions import Fraction

PARAMS = {'n': 12, 'P': 8}
ANSWER = 52
VARIANTS = [{'n': 10}, {'P': 12}, {'n': 5, 'P': 20}]


def solve(n=12, P=8):
    s = Fraction(P, 4)
    v = n * P - 2 * (n - 1) * s
    return int(v) if v.denominator == 1 else float(v)


def check(n=12, P=8):
    from collections import Counter
    edges = Counter()
    for i in range(n):
        for e in (("top", i), ("bottom", i), ("slant", i), ("slant", i + 1)):
            edges[e] += 1
    v = Fraction(P, 4) * sum(1 for c in edges.values() if c == 1)
    return int(v) if v.denominator == 1 else float(v)
