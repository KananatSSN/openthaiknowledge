"""ข้อ 13 — 50 gaps.

``check`` plants the trees one by one; g is the gap."""
PARAMS = {'g': 30}
ANSWER = 51
VARIANTS = [{'g': 50}]


def solve(g=30):
    return 1500 // g + 1


def check(g=30):
    return len(list(range(0, 1500 + 1, g)))

