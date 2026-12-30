"""ข้อ 23 — 100(t − 8) = 80(t + 4).

``check`` tries the times; e is the 8 minutes."""
PARAMS = {'e': 8}
ANSWER = 56
VARIANTS = [{'e': 6}]


def solve(e=8):
    return (100 * e + 320) // 20


def check(e=8):
    return next(t for t in range(e + 1, 2000) if 100 * (t - e) == 80 * (t + 4))

