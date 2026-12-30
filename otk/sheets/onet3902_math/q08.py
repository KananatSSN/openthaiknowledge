"""ข้อ 8 — The steps have the same total length as the cut sides: 2 · (15 + 20) = 70.

``check`` walks around the figure for several step sizes; b is the 20."""
PARAMS = {'b': 20}
ANSWER = 70
VARIANTS = [{'b': 24}]


def solve(b=20):
    return 2 * (15 + b)


def check(b=20):
    out = set()
    for x, y in ((3, 9), (4, 8), (2, 10)):
        p = [(0, 15), (b, 15), (b, 13), (b - x, 13), (b - x, y), (8, y), (8, 0), (0, 0)]
        out.add(sum(abs(s[0] - t[0]) + abs(s[1] - t[1]) for s, t in zip(p, p[1:] + p[:1])))
    return out.pop() if len(out) == 1 else None

