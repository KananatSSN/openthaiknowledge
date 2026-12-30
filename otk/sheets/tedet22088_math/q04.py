"""ข้อ 4 — 14 rounds of 7 with 4 white beads, and a black one.

``check`` lays the beads; n is their number."""
PARAMS = {'n': 99}
ANSWER = 56
VARIANTS = [{'n': 103}]


def solve(n=99):
    a, b = divmod(n, 7)
    return 4 * a + 'BWBWWBW'[:b].count('W')


def check(n=99):
    return sum(k % 7 in (2, 4, 5, 0) for k in range(1, n + 1))

