"""ข้อ 43 — with x = mean + z·s both the coefficients and their products with z must add to 0. Choice 1: −1 + 2 + 2 − 3 = 0 and 3 − 0.9 + 0.9 − 3 = 0.

``z`` are the standard marks. The answer lists the right choices. ``check`` uses two pairs of mean and deviation."""
PARAMS = {'z': (-3, -0.45, 0.45, 1)}
ANSWER = (1,)
VARIANTS = [{'z': (1, 0, 2, 3)}, {'z': (0, 1, 2, 2)}, {'z': (1, 1, 1, 1)}]
ROWS = ((-1, 2, 2, -3), (-1, 1, 1, -3), (1, -2, 3, -3), (1, -1, 1, -1))


def solve(z):
    return tuple(i for i, r in enumerate(ROWS, 1) if sum(r) == 0 and abs(sum(c * v for c, v in zip(r, z))) < 1e-9)


def check(z):
    good = lambda r, m, s: abs(sum(c * (m + v * s) for c, v in zip(r, z))) < 1e-9
    return tuple(i for i, r in enumerate(ROWS, 1) if good(r, 50, 10) and good(r, 7, 3))
