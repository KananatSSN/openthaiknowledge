"""ข้อ 9 — The steps do not change the way round: 2(48 + 8) + 2(48 + 10).

``check`` walks round two stepped figures; w is the 48."""
PARAMS = {'w': 48}
ANSWER = 228
VARIANTS = [{'w': 60}]


def solve(w=48):
    return 4 * w + 2 * (8 + 10)


def check(w=48):
    total = 0
    for h in (8, 10):
        for cut in ((9, 2, 8, 2), (12, 3, 9, 1)):
            p = [(0, 0), (0, h), (w, h), (w, cut[1] + cut[3]), (w - cut[0], cut[1] + cut[3]), (w - cut[0], cut[1]), (w - cut[0] - cut[2], cut[1]), (w - cut[0] - cut[2], 0)]
            total += sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(p, p[1:] + p[:1]))
    return total / 2                             # two shapes of steps for each height

