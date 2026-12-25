"""ข้อ 17 — x² → 0 from above, where f = 2x − 1 → −1; 1 − x → 1 from above, where f = 3x → 3. Together 2.

``b`` is the 1 of 2x − 1 and ``c`` the 3 of 3x. ``check`` puts in a small negative x."""
PARAMS = {'b': 1, 'c': 3}
ANSWER = 2
TOL = 1e-5
VARIANTS = [{'b': 4}, {'c': 5}, {'b': 0, 'c': -1}]


def solve(b, c):
    return c - b


def check(b, c):
    f = lambda x: x * x if x < 0 else 2 * x - b if x < 1 else c * x
    x = -1e-7
    return f(x * x) + f(1 - x)
