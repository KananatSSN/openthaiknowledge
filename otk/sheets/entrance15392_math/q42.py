"""ข้อ 42 — cream = 2·sugar − 7, and both = neither makes cream + sugar = 20: sugar 9, cream 11.

``check`` tries every split of the drinkers."""
PARAMS = {'n': 20}
ANSWER = 11
VARIANTS = [{'n': 23}]


def solve(n=20):
    return n - (n + 7) / 3


def check(n=20):
    r = {c + b for b in range(n + 1) for c in range(n + 1) for s in range(n + 1)
         if c + s + 2 * b == n and c + b == 2 * (s + b) - 7}
    return r.pop() if len(r) == 1 else None
