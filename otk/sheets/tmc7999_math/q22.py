"""ข้อ 22 — w ≤ 2b and w + b ≥ 100 give b ≥ 34, so r ≥ 4b = 136.

``check`` searches the numbers; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 136
VARIANTS = [{'n': 200}]


def solve(n=100):
    return 4 * ((n + 2) // 3)


def check(n=100):
    r = 0
    while True:
        if any(2 * b >= w and 4 * b <= r and w + b >= n for b in range(r // 4 + 1) for w in (2 * b,)):
            return r
        r += 1

