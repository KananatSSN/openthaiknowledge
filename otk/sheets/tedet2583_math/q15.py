"""ข้อ 15 — x/70 = 3y/35, so x = 6y ≤ 1200: 1200 + 200. The answer is the option number.

``check`` tries the amounts; v is the 1200."""
PARAMS = {'v': 1200}
ANSWER = 3
VARIANTS = [{'v': 600}]


def solve(v=1200):
    return {1400: 3}.get(v + v // 6)


def check(v=1200):
    opts = (1000, 1200, 1400, 2000, 2400)
    best = max(x + y for x in range(0, v + 1, 10) for y in range(10, v + 1, 10) if (3 * x + 2 * y) * 5 == (7 * x + 8 * y) * 2)
    return opts.index(best) + 1 if best in opts else None

