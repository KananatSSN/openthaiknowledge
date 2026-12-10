"""ข้อ 7 — base 10 and height 5 give 1/2 × 10 × 5 = 25 cm² (option 4).

The answer is the area for height h and base k·h. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'h': 5, 'k': 2}
ANSWER = 25
VARIANTS = [{'h': 8}, {'k': 3}, {'h': 7, 'k': 4}]
TOL = 1e-9


def solve(h=5, k=2):
    v = Fraction(k * h * h, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(h=5, k=2):
    P = [(0, 0), (k * h, 0), (1, h)]
    return abs(sum(P[i][0] * P[(i + 1) % 3][1] - P[(i + 1) % 3][0] * P[i][1] for i in range(3))) / 2
