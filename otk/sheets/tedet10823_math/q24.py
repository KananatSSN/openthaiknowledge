"""ข้อ 24 — ON is parallel to AB and half as long: (a), (b) and (d) hold. The answer is the option number.

``check`` computes with coordinates; k is the ratio given in (d)."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = 5
VARIANTS = [{'k': 3}]


def solve(k=2):
    return 5 if k == 2 else 1


def check(k=2):
    w, h = Fraction(6), Fraction(4)
    A, B, C, D, N = (0, h), (0, 0), (w, 0), (w, h), (w / 2, 0)
    O_ = (w / 2, h / 2)
    # R: the line AN is y = h - 2hx/w, the line BD is y = hx/w
    R = (w / 3, h / 3)
    assert R[1] == h - 2 * h * R[0] / w == h * R[0] / w

    def d2(p, r):
        return (p[0] - r[0]) ** 2 + (p[1] - r[1]) ** 2
    sim = d2(R, O_) / d2(R, B) == d2(R, N) / d2(R, A) == d2(O_, N) / d2(B, A)
    ok = (d2(B, N) == d2(C, N) and D[1] == h, sim, d2(A, B) == 9 * d2(O_, N), h - R[1] == k * R[1])
    return {(1, 1, 0, 0): 1, (1, 0, 1, 0): 2, (0, 1, 0, 1): 3, (1, 1, 1, 0): 4, (1, 1, 0, 1): 5}.get(tuple(map(int, ok)))

