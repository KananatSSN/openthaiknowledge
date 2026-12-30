"""ข้อ 15 — 1 + 1 is not possible, 41 is prime and 20 · 19 = 380 < 390; 34 = 20 + 14 may happen. The answer is the option number.

``check`` lists all pairs; n is the 20."""
PARAMS = {'n': 20}
ANSWER = 2
VARIANTS = [{'n': 17}]


def solve(n=20):
    return 2 if n + n - 1 >= 34 else None


def check(n=20):
    pairs = [(a, b) for a in range(1, n + 1) for b in range(1, a)]
    hits = [sum(a + b == 2 for a, b in pairs), sum(a + b == 34 for a, b in pairs), sum(a * b == 41 for a, b in pairs), sum(a * b == 390 for a, b in pairs)]
    return next((k for k, h in enumerate(hits, 1) if 0 < h < len(pairs)), None)

