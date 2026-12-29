"""ข้อ 36 — (x + 1)³ = −3, so x = −1 − ∛3.

``check`` bisects the cubic."""
PARAMS = {'c': 4}
ANSWER = -1 - 3 ** (1 / 3)
VARIANTS = [{'c': 9}]


def solve(c=4):
    return -1 - (c - 1) ** (1 / 3)


def check(c=4):
    lo, hi = -20.0, 20.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x ** 3 + 3 * x * x + 3 * x + c < 0 else (lo, x)
    return lo
