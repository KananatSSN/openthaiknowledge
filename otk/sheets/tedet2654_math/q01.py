"""ข้อ 1 — 230 minutes less the break, then half of 220 − 10.

``check`` tries the lengths; b is the break of 10 minutes."""
PARAMS = {'b': 10}
ANSWER = 105
VARIANTS = [{'b': 20}]


def solve(b=10):
    both = (24 * 60 + 3 * 60 + 20) - (23 * 60 + 30) - b
    return (both - 10) // 2


def check(b=10):
    def clock(m):
        return (23 * 60 + 30 + m) % (24 * 60)
    return next(m for m in range(1, 300) if clock(m + 10 + b + m) == 3 * 60 + 20)

