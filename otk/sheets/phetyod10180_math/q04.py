"""ข้อ 4 — x = 3/2 gives 5f(0) = 3, so f(0) = 0.6.

``check`` finds f from the pair of equations at ±t and takes the mean; p is the first coefficient."""
PARAMS = {'p': 3}
ANSWER = 0.6
VARIANTS = [{'p': 4}]


def solve(p=3):
    return 3 / (p + 2)


def check(p=3):
    def f(t):
        # p·u + 2v = t + 3, p·v + 2u = −t + 3
        return (p * (t + 3) - 2 * (3 - t)) / (p * p - 4)
    for x in (0, 1, 5):
        assert abs(p * f(2 * x - 3) + 2 * f(3 - 2 * x) - 2 * x) < 1e-9
    return (f(1) + f(-1)) / 2
