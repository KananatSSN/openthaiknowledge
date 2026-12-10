"""ข้อ 18 — the differences are 2, 3, 4, 5, 6, …, so aₙ = 7 + (2 + 3 + … + n) = 6 + n(n + 1)/2 and a₄₀ = 826.

The answer is the term asked for. ``check`` walks the sequence."""

PARAMS = {'first': 7, 'step0': 2, 'n': 40}
ANSWER = 826
VARIANTS = [{'n': 10}, {'first': 1, 'step0': 1, 'n': 25}, {'first': -5, 'step0': 4, 'n': 30}]


def solve(first=7, step0=2, n=40):
    k = n - 1                                         # differences step0, …, step0 + k − 1
    return first + k * step0 + k * (k - 1) // 2


def check(first=7, step0=2, n=40):
    term, step = first, step0
    for _ in range(n - 1):
        term += step
        step += 1
    return term
