"""ข้อ 30 — 20² + 21.

``check`` fills the groups; g is the group and the place."""
PARAMS = {'g': 21}
ANSWER = 421
VARIANTS = [{'g': 19}]


def solve(g=21):
    return (g - 1) ** 2 + g


def check(g=21):
    last = 0
    for k in range(1, g):
        last += 2 * k - 1
    return last + g
