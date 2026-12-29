"""ข้อ 32 — x² → 0⁺ gives −1, and x − 1 → 0⁺ gives −1/3.

``check`` evaluates close to each point."""
PARAMS = {'c': 2}
ANSWER = -1.3333333333333333
TOL = 1e-6
VARIANTS = [{'c': 1}, {'c': 3}]


def solve(c=2):
    return -1 - 1 / (1 + c)


def check(c=2):
    def f(x):
        return x * x if x > 1 else x - 1 if x > 0 else 0
    e = 1e-7
    return f((0 - e) ** 2) + f(1 + e - 1) / (1 + e + c)
