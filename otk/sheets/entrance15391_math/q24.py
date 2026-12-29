"""ข้อ 24 — 5·1 − 3·1 = 2.

``check`` adds many terms."""
PARAMS = {'a': 5}
ANSWER = 2
VARIANTS = [{'a': 7}]
TOL = 1e-4


def solve(a=5):
    return a - 3


def check(a=5):
    return sum(a * 0.5 ** n - 3 / (n * (n + 1)) for n in range(1, 100001))
