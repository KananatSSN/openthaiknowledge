"""ข้อ 7 — only ค (step −2) and ง (step 2) have a constant difference; ก's differences grow and ข's alternate: 2.

The answer is how many of the listed sequences are arithmetic. ``check`` rebuilds each from its first
two terms and compares."""

PARAMS = {'seqs': ((1, 3, 6, 10, 15, 21), (1, -1, 1, -1, 1, -1), (100, 98, 96, 94, 92, 90),
                   (-7, -5, -3, -1, 1, 3))}
ANSWER = 2
VARIANTS = [{'seqs': ((2, 4, 6), (1, 2, 4), (5, 5, 5))}, {'seqs': ((0, 1, 3, 6), (3, 1, -1, -3))},
            {'seqs': ((1, 4, 9), (2, 3, 5), (10, 20, 30), (9, 6, 3, 0))}]


def solve(seqs=PARAMS['seqs']):
    return sum(1 for s in seqs if len({b - a for a, b in zip(s, s[1:])}) == 1)


def check(seqs=PARAMS['seqs']):
    return sum(1 for s in seqs if list(s) == [s[0] + i * (s[1] - s[0]) for i in range(len(s))])
