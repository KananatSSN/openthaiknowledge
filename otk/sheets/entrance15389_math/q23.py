"""ข้อ 23 — the numerator is (x − 2)(x² − 1), so f(x) = x − 2 elsewhere.

``check`` evaluates the fraction close to −1 and 1."""
PARAMS = {'r': 2}                               # the third root of the numerator
ANSWER = '-3, -1'                               # f(−1), f(1)
VARIANTS = [{'r': -2}, {'r': 5}]


def solve(r=2):
    return f'{-1 - r}, {1 - r}'


def check(r=2):
    def f(x):
        return (x ** 3 - r * x * x - x + r) / (x * x - 1)
    return ', '.join(str(round((f(a + 1e-4) + f(a - 1e-4)) / 2)) for a in (-1, 1))
