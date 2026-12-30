"""ข้อ 19 — Im(z − 5) = Im z, so A lies between the heights −1 and 1, while the ellipse B lies between 3 and 7: no common point.

``check`` compares the sets on a net; shift is the height of the middle of the square (5 would mean Im z − 5)."""
from math import hypot, sqrt

PARAMS = {'shift': 0}
ANSWER = 'A ∩ B = ∅'
VARIANTS = [{'shift': 5}]


def solve(shift=0):
    # B: (x − 6)²/9 + (y − 5)²/4 ≤ 1; the farthest corner of the square is (4, shift ± 1)
    if shift + 1 <= 3:
        return 'A ∩ B = ∅'
    far = 4 / 9 + (abs(shift - 5) + 1) ** 2 / 4
    return 'A ⊂ B' if far <= 1 else 'ตัดกันบางส่วน'


def check(shift=0):
    A, B = set(), set()
    for j in range(0, 101):
        for k in range(-30, 101):
            x, y = j / 10, k / 10
            if abs(j - 50) < 10 and abs(k - 10 * shift) < 10:
                A.add((j, k))
            if hypot(x - 6 + sqrt(5), y - 5) + hypot(x - 6 - sqrt(5), y - 5) <= 6 + 1e-12:
                B.add((j, k))
    return 'A ∩ B = ∅' if not A & B else 'A ⊂ B' if A < B else 'B ⊂ A' if B < A else 'ตัดกันบางส่วน'
