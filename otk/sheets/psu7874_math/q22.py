"""ข้อ 22 — OA × OB = (b, −ab, −1), so b²(1 + a²) + 1 = 154: b = 3, a = 4, and the volume |OC · (OA × OB)| = a²b = 48.

The answer is the volume. ``area2`` is the parallelogram's area squared. ``check`` searches a, b with numpy."""

from fractions import Fraction

PARAMS = {'area2': 154}
ANSWER = 48
VARIANTS = [{'area2': 51}, {'area2': 101}, {'area2': 290}]


def solve(area2=154):
    out = set()
    for b in range(1, 100):
        rest = Fraction(area2 - 1, b * b) - 1
        if rest > 0 and rest.denominator == 1:
            a = int(rest) ** 0.5
            if a == int(a):
                out.add(int(a) ** 2 * b)
    return out.pop() if len(out) == 1 else None


def check(area2=154):
    import numpy as np
    out = set()
    for a in range(1, 60):
        for b in range(1, 60):
            OA, OB, OC = np.array([a, 1, 0]), np.array([1, 0, b]), np.array([1, a, b])
            if int(np.cross(OA, OB) @ np.cross(OA, OB)) == area2:
                out.add(int(round(abs(np.linalg.det(np.array([OA, OB, OC]))))))
    return out.pop() if len(out) == 1 else None
