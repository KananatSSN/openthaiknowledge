"""ข้อ 15 — 5, 12, 21, 32 has second difference 2: b(n) = n² + 4n, and n² + 4n = 480 gives n = 20.

The answer is n. ``solve`` solves the quadratic; ``check`` extends the pattern by its differences."""

PARAMS = {'first': (5, 12, 21, 32), 'target': 480}
ANSWER = 20
VARIANTS = [{'target': 96}, {'target': 1020}, {'first': (3, 8, 15, 24), 'target': 99}]


def solve(first=(5, 12, 21, 32), target=480):
    import math
    a = (first[2] - 2 * first[1] + first[0]) / 2
    b = first[1] - first[0] - 3 * a
    c = first[0] - a - b
    n = (-b + math.sqrt(b * b - 4 * a * (c - target))) / (2 * a)
    return round(n) if abs(n - round(n)) < 1e-9 else None


def check(first=(5, 12, 21, 32), target=480):
    seq = list(first)
    while seq[-1] < target:
        seq.append(3 * seq[-1] - 3 * seq[-2] + seq[-3])
    return seq.index(target) + 1 if target in seq else None
