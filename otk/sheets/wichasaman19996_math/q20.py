"""ข้อ 20 — x² + bx + c = 0 has real roots when b² ≥ 4c: none for b = 1, c = 1 for b = 2, c = 1, 2 for b = 3
and all four for b = 4: 7 pairs.

The answer is how many (b, c) ∈ S² give real roots. ``check`` tests whether the parabola's lowest point,
at x = −b/2, is on or below the axis."""

PARAMS = {'S': (1, 2, 3, 4)}
ANSWER = 7
VARIANTS = [{'S': (1, 2, 3, 4, 5, 6)}, {'S': (-2, -1, 1, 2)}, {'S': (2, 5, 9)}]


def solve(S=(1, 2, 3, 4)):
    return sum(1 for b in S for c in S if b * b - 4 * c >= 0)


def check(S=(1, 2, 3, 4)):
    return sum(1 for b in S for c in S if (-b / 2) ** 2 + b * (-b / 2) + c <= 0)
