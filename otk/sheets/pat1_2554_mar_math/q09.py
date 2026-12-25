"""ข้อ 9 — the ellipse is (x + 3)²/25 + (y + 2)²/4 = 1 and the hyperbola (x + 3)²/25 − (y + 2)²/4 = 1: ก is right. (y + 2)² = 4(x − 2) passes through
the vertex (2, −2): ข is right.

``h`` and ``p`` are the 164 and 12. The answer is (ก, ข). ``check`` puts points into the printed equations."""
PARAMS = {'h': 164, 'p': 12}
ANSWER = (True, True)
VARIANTS = [{'h': 100}, {'p': 0}, {'p': -28}]


def solve(h, p):
    # 4(x + 3)² − 25(y + 2)² = h − 64, and (y + 2)² = 4x + 4 − p
    return h - 64 == 100, p in (4 * 2 + 4, 4 * -8 + 4)


def check(h, p):
    oval = lambda x, y: 4 * x * x + 25 * y * y + 24 * x + 100 * y + 36
    hyper = lambda x, y: 4 * x * x - 25 * y * y + 24 * x - 100 * y - h
    ends = [(x, -2) for x in range(-20, 21) if oval(x, -2) == 0]
    short = [y for y in range(-20, 21) if oval(-3, y) == 0]
    # where (x + 3)² is twice a² the hyperbola is b above its axis
    x, y = -3 + 50 ** 0.5, -2 + (short[-1] - short[0]) / 2
    return all(hyper(*e) == 0 for e in ends) and abs(hyper(x, y)) < 1e-9, any(y * y + 4 * y - 4 * x + p == 0 for x, y in ends)
