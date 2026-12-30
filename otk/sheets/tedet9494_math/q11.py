"""ข้อ 11 — Every cut counts twice.

``check`` adds the pieces for some places of the cuts; w is the length."""
PARAMS = {'w': 15}
ANSWER = 96
VARIANTS = [{'w': 17}]


def solve(w=15):
    return 2 * (w + 6) + 2 * (2 * 6 + w)


def check(w=15):
    sums = set()
    for a in range(1, w - 1):
        for b in range(a + 1, w):
            for c in range(1, 6):
                sums.add(sum(2 * (x + y) for x in (a, b - a, w - b) for y in (c, 6 - c)))
    assert len(sums) == 1
    return sums.pop()

