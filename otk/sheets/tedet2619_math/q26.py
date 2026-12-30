"""ข้อ 26 — 2 · 3 · 2.

``check`` picks from the real pieces; n lists the numbers of notes, tens and ones."""
PARAMS = {'n': (2, 2, 1)}
ANSWER = 12
VARIANTS = [{'n': (2, 3, 1)}]


def solve(n=(2, 2, 1)):
    return n[0] * (n[1] + 1) * (n[2] + 1)


def check(n=(2, 2, 1)):
    pieces = [100] * n[0] + [10] * n[1] + [1] * n[2]
    picks = {tuple(sorted(v for k, v in enumerate(pieces) if m >> k & 1)) for m in range(2 ** len(pieces))}
    return sum(sum(p) >= 100 for p in picks)

