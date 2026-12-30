"""ข้อ 14 — 9, 12, 18, 24, 36 and 72.

``check`` divides; r is the remainder."""
PARAMS = {'r': 8}
ANSWER = 6
VARIANTS = [{'r': 5}]


def solve(r=8):
    return sum((80 - r) % d == 0 for d in range(r + 1, 81))


def check(r=8):
    return sum(80 % d == r for d in range(1, 200))

