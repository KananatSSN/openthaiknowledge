"""ข้อ 10 — 2ⁿ > 200 needs n = 8.

``check`` folds step by step; h is the 10 cm."""
PARAMS = {'h': 10}
ANSWER = 8
VARIANTS = [{'h': 30}]


def solve(h=10):
    return (20 * h).bit_length()


def check(h=10):
    thick, n = 0.5, 0
    while thick <= 10 * h:
        thick *= 2
        n += 1
    return n

