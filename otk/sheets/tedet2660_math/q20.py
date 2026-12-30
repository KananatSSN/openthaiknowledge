"""ข้อ 20 — 3 · 3 · 2.

``check`` tests all numbers; d lists the cards."""
PARAMS = {'d': (0, 1, 2, 3)}
ANSWER = 18
VARIANTS = [{'d': (4, 1, 2, 3)}]


def solve(d=(0, 1, 2, 3)):
    return sum(v > 0 for v in d) * 3 * 2


def check(d=(0, 1, 2, 3)):
    return sum(len(set(str(v))) == 3 and set(str(v)) <= set(map(str, d)) for v in range(100, 1000))

