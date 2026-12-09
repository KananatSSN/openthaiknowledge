"""ข้อ 1.1 — n = 4 people with s mL each pass half of what they then hold along the line, the last back to the first: the first ends with
s/2 + (2ⁿ − 1)s/2ⁿ = 23s/16 = 1380, so s = 960 and the total is 4s = 3840 mL.

The answer is the total. ``solve`` uses the closed form; ``check`` runs the pours with s = 1 and scales.
"""

from fractions import Fraction

PARAMS = {"F": 1380, "n": 4}
ANSWER = 3840
VARIANTS = [{"F": 2300}, {"n": 3, "F": 1100}, {"n": 5, "F": 2457}]


def solve(F=1380, n=4):
    s = Fraction(F) / (Fraction(1, 2) + Fraction(2 ** n - 1, 2 ** n))
    total = n * s
    return int(total) if total.denominator == 1 else float(total)


def check(F=1380, n=4):
    w = [Fraction(1)] * n
    for i in range(n):
        give = w[i] / 2
        w[i] -= give
        w[(i + 1) % n] += give
    total = n * Fraction(F) / w[0]
    return int(total) if total.denominator == 1 else float(total)
