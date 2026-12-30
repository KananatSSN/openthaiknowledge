"""ข้อ 24 — 32 pines and 64 of the other trees.

``check`` walks along the edge; s lists the sides."""
PARAMS = {'s': (30, 50)}
ANSWER = 96
VARIANTS = [{'s': (40, 50)}]


def solve(s=(30, 50)):
    return 3 * (2 * (s[0] + s[1]) // 5)


def check(s=(30, 50)):
    w, h = s
    pines = {(x, y) for x in range(0, w + 1, 5) for y in range(0, h + 1, 5) if x in (0, w) or y in (0, h)}
    return len(pines) + 2 * len(pines)

