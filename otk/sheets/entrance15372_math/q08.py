"""ข้อ 8 — B = [−2, 2] and A takes in [−√3, √3], so only 1.732 < |x| ≤ 2 is left.

``check`` tests the members of each option."""
PARAMS = {'c': 3}                               # c − x²
ANSWER = '3'
VARIANTS = [{'c': 2.7}]
_O = ((-1.6, 1.6), (-1.7, 1.7), (-1.8, 1.8), (-1.8, 1.7))


def solve(c=3):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(c ** 0.5 < abs(x) <= 2 for x in o))


def check(c=3):
    return ', '.join(str(i) for i, o in enumerate(_O, 1)
                     if all(abs(2 - x * x) <= 2 and not (c - x * x) / (x + 2) >= 0 for x in o))
