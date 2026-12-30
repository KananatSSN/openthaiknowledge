"""ข้อ 8 — The steps have the same total length as the cut sides: 2 · (10 + 15) = 50.

``check`` walks around the figure for several step sizes; b is the 15."""
PARAMS = {'b': 15}
ANSWER = 50
VARIANTS = [{'b': 18}]


def solve(b=15):
    return 2 * (10 + b)


def check(b=15):
    out = set()
    for x, y in ((3, 7), (4, 6), (2, 5)):
        p = [(0, 0), (b, 0), (b, 10), (x + 6, 10), (x + 6, y), (x, y), (x, 3), (0, 3)]
        out.add(sum(abs(s[0] - t[0]) + abs(s[1] - t[1]) for s, t in zip(p, p[1:] + p[:1])))
    return out.pop() if len(out) == 1 else None

