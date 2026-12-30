"""ข้อ 18 — 289 stones, 32 of them white.

``check`` draws the figure; n is its number."""
PARAMS = {'n': 8}
ANSWER = 225
VARIANTS = [{'n': 6}]


def solve(n=8):
    return (2 * n + 1) ** 2 - 2 * 4 * n


def check(n=8):
    black = white = 0
    for x in range(-n, n + 1):
        for y in range(-n, n + 1):
            if abs(x) + abs(y) == n:
                white += 1
            else:
                black += 1
    return black - white

