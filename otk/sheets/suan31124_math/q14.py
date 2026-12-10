"""ข้อ 14 — 8x − 20 = 180 gives x = 25: angles 30°, 90° and 60°, a right triangle (option 1).

The answer is the option (1 right, 2 equilateral, 3 isosceles, 4 obtuse). ``check`` tries x."""

from fractions import Fraction

PARAMS = {'t': ((1, 5), (5, -35), (2, 10))}
ANSWER = 1
VARIANTS = [{'t': ((1, 20), (1, 20), (1, 20))}, {'t': ((1, 5), (5, -15), (2, 10))}, {'t': ((1, 0), (1, 0), (2, 0))}]


def solve(t=((1, 5), (5, -35), (2, 10))):
    x = Fraction(180 - sum(c for m, c in t), sum(m for m, c in t))
    angs = sorted(m * x + c for m, c in t)
    if angs[0] == angs[2]:
        return 2
    if angs[2] == 90:
        return 1
    if angs[2] > 90:
        return 4
    return 3 if len(set(angs)) < 3 else 0


def check(t=((1, 5), (5, -35), (2, 10))):
    for i in range(1, 3600):
        x = i / 20
        angs = sorted(m * x + c for m, c in t)
        if abs(sum(angs) - 180) < 1e-9:
            if abs(angs[0] - angs[2]) < 1e-9:
                return 2
            if abs(angs[2] - 90) < 1e-9:
                return 1
            if angs[2] > 90:
                return 4
            return 3 if len({round(a, 9) for a in angs}) < 3 else 0
    return None
