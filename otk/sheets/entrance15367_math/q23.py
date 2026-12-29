"""ข้อ 23 — the corners give 25a, 70 and 10a + 60; a = 4 makes both of the others 100.

``check`` tries each a over all whole points."""
PARAMS = {'best': 100}
ANSWER = 4
VARIANTS = [{'best': 150}, {'best': 90}]


def solve(best=100):
    return next(a for a in range(1, 100) if max(25 * a, 70, 10 * a + 60) == best)


def check(best=100):
    pts = [(x, y) for x in range(26) for y in range(36) if 2 * x + y <= 50 and x + 2 * y <= 70]
    return next(a for a in range(1, 100) if max(a * x + 2 * y for x, y in pts) == best)
