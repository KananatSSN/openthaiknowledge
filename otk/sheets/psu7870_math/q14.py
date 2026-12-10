"""ข้อ 14 — 400a + 200b = 20000 means b = 100 − 2a, and 8a + 27b ≤ 1000 needs a ≥ 37: a = 37, b = 26, 63 cubes.

The answer is the most cubes. ``solve`` steps a; ``check`` steps b."""

PARAMS = {'w': (400, 200), 'v': (8, 27), 'W': 20000, 'V': 1000}
ANSWER = 63
VARIANTS = [{'V': 1200}, {'V': 2000}, {'W': 10000}]


def solve(w=(400, 200), v=(8, 27), W=20000, V=1000):
    best = None
    for a in range(W // w[0] + 1):
        rest = W - a * w[0]
        if rest % w[1] == 0 and a * v[0] + rest // w[1] * v[1] <= V:
            best = max(best or 0, a + rest // w[1])
    return best


def check(w=(400, 200), v=(8, 27), W=20000, V=1000):
    best = None
    for b in range(W // w[1] + 1):
        rest = W - b * w[1]
        if rest % w[0] == 0 and (rest // w[0]) * v[0] + b * v[1] <= V:
            best = max(best or 0, b + rest // w[0])
    return best
