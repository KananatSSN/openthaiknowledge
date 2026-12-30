"""ข้อ 21 — 5 − a is 1 to 4: b is 5 − a, and also 1 for 4.

``check`` tests all pairs; n is the 5."""
PARAMS = {'n': 5}
ANSWER = 5
VARIANTS = [{'n': 10}]


def solve(n=5):
    return sum(1 for m in range(1, n) for k in range(1, n) if m % (k * k) == 0)


def check(n=5):
    return sum(any(k * k * b == n - a for k in range(1, 20)) for a in range(1, n) for b in range(1, n + 1))

