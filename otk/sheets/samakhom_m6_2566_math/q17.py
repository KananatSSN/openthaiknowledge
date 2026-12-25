"""ข้อ 17 — near 0 the top is x and the bottom x/3 − x/2 = −x/6: −6.

``m`` is the 2 of 1 − 2x. ``check`` puts small x of both signs in."""
PARAMS = {'m': 2}
ANSWER = -6
TOL = 1e-4
VARIANTS = [{'m': 1}, {'m': -4}, {'m': 5}]


def solve(m):
    return -3 * m


def check(m):
    g = lambda x: ((1 + 3 * x ** 4) ** (1 / 3) - (1 - m * x) ** 0.5) / ((1 + x) ** (1 / 3) - (1 + x) ** 0.5)
    return (g(1e-4) + g(-1e-4)) / 2
