"""ข้อ 23 — b² − 7b + 6 = 0 gives b = 1 or 6, and two blue balls have the chance 0 or 15/36 = 5/12: two of the options are right.

``check`` counts pairs for every b; w is the number of white balls."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'w': 3}
ANSWER = (0, 5 / 12)
VARIANTS = [{'w': 6}]


def solve(w=3):
    # (w + b)(w + b − 1) = 4wb: (w − b)² = w + b
    out = []
    for b in range(1, 200):
        if (w - b) ** 2 == w + b:
            out.append(float(Fraction(b * (b - 1), (w + b) * (w + b - 1))))
    return tuple(out)


def check(w=3):
    out = []
    for b in range(1, 40):
        pairs = list(combinations('w' * w + 'b' * b, 2))
        if 2 * sum(p != q for p, q in pairs) == len(pairs):
            out.append(sum(p == q == 'b' for p, q in pairs) / len(pairs))
    return tuple(out)
