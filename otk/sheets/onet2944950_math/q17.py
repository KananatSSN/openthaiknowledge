"""ข้อ 17 — 27 · 81 · 3⁵ = 3¹², whose twelfth root is 3; 3 − (−5) = 8.

``check`` takes the roots one after the other with whole numbers; e is the 5 in 3⁵."""
PARAMS = {'e': 5}
ANSWER = 8
VARIANTS = [{'e': 17}]


def solve(e=5):
    return 3 ** ((3 + 4 + e) // 12) + 5


def check(e=5):
    v = 27 * 81 * 3 ** e
    for p in (2, 3, 2):
        v = next(k for k in range(round(v ** (1 / p)) + 2) if k ** p == v)
    return v - next(k for k in range(-10, 1) if k ** 3 == -125)

