"""ข้อ 23 — 1, 4, 9, 16 and 25.

``check`` opens and shuts the lockers; n is their number."""
PARAMS = {'n': 30}
ANSWER = 5
VARIANTS = [{'n': 40}]


def solve(n=30):
    return sum(k * k <= n for k in range(1, n + 1))


def check(n=30):
    open_now = [False] * (n + 1)
    for p in range(1, n + 1):
        for k in range(p, n + 1, p):
            open_now[k] = not open_now[k]
    return sum(open_now)

