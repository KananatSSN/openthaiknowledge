"""ข้อ 39 — the rows are perpendicular: 2a − 2b + 2 = 0 and a + 2b + 4 = 0 give a = −2, b = −1 (and a² + b² + 4 = 9);
a² − b² = 3.

r1 and r3 are the known rows and c the end of row 2. ``check`` tests whole numbers in AAᵗ = 9I."""
from fractions import Fraction

PARAMS = {'r1': (2, -2, 1), 'c': 2, 'r3': (1, 2, 2)}
ANSWER = 3
VARIANTS = [{'c': -2}, {'r1': (2, 1, -2), 'c': 1}, {'r1': (2, 1, -2), 'r3': (-2, 2, -1)}]


def solve(r1, c, r3):
    d = r1[0] * r3[1] - r1[1] * r3[0]
    a = Fraction(-c * r1[2] * r3[1] + r1[1] * c * r3[2], d)
    b = Fraction(-c * r3[2] * r1[0] + r3[0] * c * r1[2], d)
    return a * a - b * b


def check(r1, c, r3):
    found = []
    for a in range(-3, 4):
        for b in range(-3, 4):
            M = (r1, (a, b, c), r3)
            if all(sum(x * y for x, y in zip(M[i], M[j])) == 9 * (i == j) for i in range(3) for j in range(3)):
                found.append(a * a - b * b)
    return found[0] if len(found) == 1 else None
