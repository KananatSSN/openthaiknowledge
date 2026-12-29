"""ข้อ 24 — The 17th of 33 scores: 7 + 6 + 2 = 15 lie below 45.

``check`` writes all scores down."""
PARAMS = {'n35': 6}
ANSWER = 45
VARIANTS = [{'n35': 16}]                        # 43 scores, the 22nd


def solve(n35=6):
    counts = ((30, 7), (35, n35), (40, 2), (45, 8), (50, 10))
    place, seen = (sum(c for _, c in counts) + 1) // 2, 0
    for score, c in counts:
        seen += c
        if seen >= place:
            return score


def check(n35=6):
    d = [30] * 7 + [35] * n35 + [40] * 2 + [45] * 8 + [50] * 10
    while len(d) > 1:
        d = d[1:-1]
    return d[0]
