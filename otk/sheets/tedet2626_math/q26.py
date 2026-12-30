"""ข้อ 26 — 8 · 6 + 15.

``check`` plays all matches; n is the 32 teams."""
PARAMS = {'n': 32}
ANSWER = 63
VARIANTS = [{'n': 16}]


def solve(n=32):
    return n // 4 * 6 + (n // 2 - 1)


def check(n=32):
    matches = 0
    for g in range(0, n, 4):
        matches += sum(a < b for a in range(g, g + 4) for b in range(g, g + 4))
    left = n // 2
    while left > 1:
        matches += left // 2
        left -= left // 2
    return matches

