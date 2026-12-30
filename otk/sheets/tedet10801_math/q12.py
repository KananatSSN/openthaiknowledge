"""ข้อ 12 — One on, two on and one back. The answer is the option number.

``check`` walks around the board; o lists the places of circle, triangle and dot, clockwise from the upper left."""
PARAMS = {'o': [(4, 6, 4), (0, 0, 5), (3, 6, 5), (3, 0, 3), (3, 0, 5)]}
ANSWER = 3
VARIANTS = [{'o': [(0, 0, 5), (3, 6, 5), (3, 0, 3), (3, 0, 5), (4, 6, 4)]}]


def solve(o=[(4, 6, 4), (0, 0, 5), (3, 6, 5), (3, 0, 3), (3, 0, 5)]):
    return o.index((19 % 8, 2 * 19 % 8, -19 % 8)) + 1


def check(o=[(4, 6, 4), (0, 0, 5), (3, 6, 5), (3, 0, 3), (3, 0, 5)]):
    shown = {1: (0, 0, 0), 3: (2, 4, 6), 4: (3, 6, 5), 5: (4, 0, 4)}
    steps = [next(s for s in range(8) if all((shown[1][j] + s * (n - 1)) % 8 == t[j] for n, t in shown.items())) for j in range(3)]
    at = [0, 0, 0]
    for _ in range(2, 21):
        at = [(x + s) % 8 for x, s in zip(at, steps)]
    return next(k for k, t in enumerate(o, 1) if list(t) == at)

