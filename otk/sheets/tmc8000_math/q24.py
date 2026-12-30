"""ข้อ 24 — w ≤ 3b and w + b ≥ 101 give b ≥ 26, so r ≥ 5b = 130.

``check`` searches the numbers; n is the 101."""
PARAMS = {'n': 101}
ANSWER = 130
VARIANTS = [{'n': 200}]


def solve(n=101):
    return 5 * ((n + 3) // 4)


def check(n=101):
    r = 0
    while True:
        if any(3 * b >= w and 5 * b <= r and w + b >= n for b in range(r // 5 + 1) for w in (3 * b,)):
            return r
        r += 1
