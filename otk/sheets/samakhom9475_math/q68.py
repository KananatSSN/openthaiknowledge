"""ข้อ 68 — With roots a/r, a, ar: a·q = 36 and q/a = 4 for q = r + 1 + 1/r, so a² = 9 and |B| = |a|³ = 27.

``check`` finds r numerically and multiplies the roots; S is the sum of the reciprocals."""
from cmath import sqrt

PARAMS = {'S': 4}
ANSWER = 27
VARIANTS = [{'S': 9}]


def solve(S=4):
    return (36 / S) ** 1.5


def check(S=4):
    found = set()
    for k in range(-400, 401):
        a = k / 20
        if not a:
            continue
        # r + 1/r = 36/a − 1
        b = 36 / a - 1
        r = (b + sqrt(b * b - 4)) / 2
        roots = (a / r, a, a * r)
        if abs(sum(roots) - 36) < 1e-9 and abs(sum(1 / x for x in roots) - S) < 1e-9:
            found.add(round(abs(roots[0] * roots[1] * roots[2]), 6))
    assert len(found) == 1
    return found.pop()
