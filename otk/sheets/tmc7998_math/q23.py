"""ข้อ 23 — w ≤ 4b and w + b ≥ 101 give b ≥ 21, so r ≥ 5b = 105.

``check`` searches the numbers; n is the 101."""
PARAMS = {'n': 101}
ANSWER = 105
VARIANTS = [{'n': 200}]


def solve(n=101):
    return 5 * ((n + 4) // 5)


def check(n=101):
    r = 0
    while not any(4 * b >= w and 5 * b <= r and w + b >= n for b in range(r // 5 + 1) for w in range(4 * b + 1)):
        r += 1
    return r

