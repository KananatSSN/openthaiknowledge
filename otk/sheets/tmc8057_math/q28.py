"""ข้อ 28 — Adding gives x + y = 10 and subtracting y − x = 4: x = 3, y = 7 and the value is 23911.

``check`` uses Cramer's rule; r is the second right side."""
from fractions import Fraction

PARAMS = {'r': 44244}
ANSWER = 23911
VARIANTS = [{'r': 38488, 's': 61512}]
PARAMS['s'] = 55756


def solve(r=44244, s=55756):
    total, gap = (r + s) // 10000, (s - r) // 2878
    x, y = (total - gap) // 2, (total + gap) // 2
    return 2011 * x + 2554 * y


def check(r=44244, s=55756):
    a, b = 3561, 6439
    det = a * a - b * b
    x, y = Fraction(s * a - b * r, det), Fraction(a * r - b * s, det)
    return int(2011 * x + 2554 * y)
