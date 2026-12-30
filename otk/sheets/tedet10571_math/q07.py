"""ข้อ 7 — (x + 5)² = 36 gives x = −11, and (−10)² + 4 = 104.

``check`` runs the programs; r is the 36."""
from math import isqrt

PARAMS = {'r': 36}
ANSWER = 104
VARIANTS = [{'r': 49}]


def solve(r=36):
    x = -5 - isqrt(r)
    return (x + 1) ** 2 + 4


def check(r=36):
    def A(x):
        return (x + 1) ** 2

    def B(x):
        return x + 4
    out = {B(A(x)) for x in range(-99, 0) if A(B(x)) == r}
    return out.pop() if len(out) == 1 else None

