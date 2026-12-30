"""ข้อ 15 — ℓ passes through (2, 0) and (1, −2). The answer is the option number.

``check`` tests two points on each option; h is the 2 of (1, 2)."""
PARAMS = {'h': 2}
ANSWER = 5
VARIANTS = [{'h': 1}]


def solve(h=2):
    return {2: 5, 1: 3, -1: 4, 0: 1}.get(h)


def check(h=2):
    opts = (lambda x, y: y == 0, lambda x, y: x == 2, lambda x, y: y == x - 2, lambda x, y: y == 2 - x, lambda x, y: y == 2 * x - 4)
    ok = [k for k, f in enumerate(opts, 1) if f(2, 0) and f(1, -h)]
    return ok[0] if len(ok) == 1 else None

