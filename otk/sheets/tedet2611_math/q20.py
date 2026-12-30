"""ข้อ 20 — 22 + 11 + 35.

``check`` tries the numbers; t is the 44."""
PARAMS = {'t': 44}
ANSWER = 68
VARIANTS = [{'t': 52}]


def solve(t=44):
    return t // 2 + t // 4 + (t // 4 + 24)


def check(t=44):
    for sweet in range(1, 100):
        bear, heart = sweet + sweet, sweet + 24
        if bear + bear == t:
            return bear + sweet + heart
    return None

