"""ข้อ 22 — 21 unordered pairs, but 4 = 1 · 4 = 2 · 2, 6 = 1 · 6 = 2 · 3 and 12 = 2 · 6 = 3 · 4 occur twice: 18 values.

``check`` tests every number; n is the number of faces."""
PARAMS = {'n': 6}
ANSWER = 18
VARIANTS = [{'n': 8}]


def solve(n=6):
    return len({a * b for a in range(1, n + 1) for b in range(a, n + 1)})


def check(n=6):
    return sum(any(v % a == 0 and v // a <= n for a in range(1, n + 1)) for v in range(1, n * n + 1))
