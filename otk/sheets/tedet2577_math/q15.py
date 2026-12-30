"""ข้อ 15 — 7y + 12 = 789 gives y = 111.

``check`` tests all numbers; s is the 789."""
PARAMS = {'s': 789}
ANSWER = 678
VARIANTS = [{'s': 614}]


def solve(s=789):
    y = (s - 12) // 7
    return s - y


def check(s=789):
    return next(s - y for y in range(1, s // 2 + 1) if divmod(s - y, y) == (6, 12))

