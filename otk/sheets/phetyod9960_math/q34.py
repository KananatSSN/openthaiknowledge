"""ข้อ 34 — 3k/8 = 3/(1 − 1/2) = 6, so k = 16.

``check`` solves for k at a very large n."""
PARAMS = {'t': 3}
ANSWER = 16
VARIANTS = [{'t': 6}]
TOL = 1e-4


def solve(t=3):
    return 8 * (t / (1 - 1 / 2)) / 3


def check(t=3):
    right, n = sum(t / 2 ** i for i in range(60)), 10 ** 7
    return (right * (2 * n + 1) ** 3 - 3 * n * n) / (3 * n ** 3 + 5)
