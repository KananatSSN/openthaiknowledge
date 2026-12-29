"""ข้อ 15 — Equal slopes: 12 = 4 + a, a = 8; continuity: 8 = 4 + 16 + b, b = −12; a − b = 20.

``check`` compares both one-sided quotients at the joint."""
PARAMS = {'p': 2}
ANSWER = 20
VARIANTS = [{'p': 3}]


def solve(p=2):
    a = 3 * p * p - 2 * p
    return a - (p ** 3 - p * p - a * p)


def check(p=2):
    h, hits = 1e-6, []
    for a in range(-100, 101):
        b = p ** 3 - p * p - a * p

        def left(x):
            return x * x + a * x + b
        if abs(((p + h) ** 3 - left(p)) / h - (left(p - h) - left(p)) / -h) < 1e-3:
            hits.append(a - b)
    assert len(hits) == 1
    return hits[0]
