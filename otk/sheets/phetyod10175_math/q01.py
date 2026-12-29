"""ข้อ 1 — Subtracting y² = xy + 8 and x² = xy + 8 gives x = ±y; only x = −y works, 2y² = 8: 2 members.

``check`` tests a grid of halves."""
PARAMS = {'c': 8}
ANSWER = 2
VARIANTS = [{'c': -8}]


def solve(c=8):
    return 2 if c > 0 else 0


def check(c=8):
    # doubled coordinates
    return sum(y * y == x * y + 4 * c and x * x == x * y + 4 * c for x in range(-40, 41) for y in range(-40, 41))
