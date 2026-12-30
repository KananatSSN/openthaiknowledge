"""ข้อ 16 — 17 · 17 white tiles have 4 · 17 + 4 black ones round them.

``check`` counts the ring; w is the number of white tiles."""
PARAMS = {'w': 289}
ANSWER = 72
VARIANTS = [{'w': 196}]


def solve(w=289):
    return 4 * next(n for n in range(99) if n * n == w) + 4


def check(w=289):
    for n in range(1, 99):
        if n * n == w:
            return (n + 2) ** 2 - w

