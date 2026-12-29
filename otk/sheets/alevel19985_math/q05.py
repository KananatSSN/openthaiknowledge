"""ข้อ 5 — g is f moved 2 to the right and 3 up, so a = −2, b = 3 and 2a + 3b = 5.

The highest points (1, 1.2) and (3, 4.2) show the move. ``check`` matches points read from the graphs."""

PARAMS = {'right': 2, 'up': 3}
ANSWER = 5
VARIANTS = [{'right': 3}, {'up': 1}, {'right': -1, 'up': -2}]


def solve(right=2, up=3):
    return -2 * right + 3 * up


def check(right=2, up=3):
    f = {-2: 0, -1: -2, 0: 0, 1: 1.2, 2: 0, 4: -4.7}
    g = {x + right: round(y + up, 1) for x, y in f.items()}
    if (right, up) == (2, 3):                    # the printed graph of g
        assert g == {0: 3, 1: 1, 2: 3, 3: 4.2, 4: 3, 6: -1.7}
    fits = [(a, b) for a in range(-6, 7) for b in range(-6, 7)
            if all(x + a in f and abs(f[x + a] + b - y) < 1e-9 for x, y in g.items())]
    (a, b), = fits
    return 2 * a + 3 * b
