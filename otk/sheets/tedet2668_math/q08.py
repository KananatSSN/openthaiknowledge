"""ข้อ 8 — 39 + 33.

``check`` uses the two weighings together; s is the weight with the son."""
PARAMS = {'s': 115}
ANSWER = 72
VARIANTS = [{'s': 117}]


def solve(s=115):
    return (s - 76) + (109 - 76)


def check(s=115):
    return s + 109 - 76 - 76

