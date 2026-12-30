"""ข้อ 23 — 7 = 5 + 2.

``check`` tries many C and D; s is the sum of the remainders."""
PARAMS = {'s': 7}
ANSWER = 2
VARIANTS = [{'s': 6}]


def solve(s=7):
    return s % 5


def check(s=7):
    found = {(c + d) % 5 for c in range(1, 60) for d in range(1, 60) if c % 5 + d % 5 == s}
    return found.pop() if len(found) == 1 else None

