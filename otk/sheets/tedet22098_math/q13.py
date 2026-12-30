"""ข้อ 13 — 27 pupils, 4 at a time.

``check`` fills round after round; n is the number of pupils."""
PARAMS = {'n': 27}
ANSWER = 7
VARIANTS = [{'n': 24}]


def solve(n=27):
    return -(-n // 4)


def check(n=27):
    return len(range(0, n, 4))

