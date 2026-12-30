"""ข้อ 23 — 2 · 2 · 2, 4 · 4, 5 · 5, so 3 · 3 · 3.

``check`` tests rules on the four examples; b is the second number."""
PARAMS = {'b': 3}
ANSWER = 27
VARIANTS = [{'b': 4}]


def solve(b=3):
    return 3 ** b


def check(b=3):
    known = ((2, 3, 8), (4, 2, 16), (5, 2, 25), (1, 6, 1))
    def rule(a, n):
        out = 1
        for _ in range(n):
            out *= a
        return out
    return rule(3, b) if all(rule(x, y) == v for x, y, v in known) else None

