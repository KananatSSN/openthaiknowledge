"""ข้อ 22 — 2 + x − x² ≥ 0 gives −1 ≤ x ≤ 2, and 2(x + 1)² > 0 leaves out −1: 0 + 1 + 2 = 3.

``check`` tests whole numbers; c is the 2."""
PARAMS = {'c': 2}
ANSWER = 3
VARIANTS = [{'c': 6}]


def solve(c=2):
    # both sides exist and 2x² + 4x + 4 − c > 0
    return sum(x for x in range(-1, 10) if c + x - x * x >= 0 and 2 * x * x + 4 * x + 4 > c)


def check(c=2):
    total = 0
    for x in range(-100, 101):
        try:
            left, right = (x * x + 5 * x + 4) ** 0.5, (c + x - x * x) ** 0.5
            total += x if left > right else 0
        except TypeError:                                   # a complex root: x is not allowed
            continue
    return total
