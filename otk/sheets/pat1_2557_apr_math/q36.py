"""ข้อ 36 — equal ratios make aₖ = s(k + 1), an arithmetic sequence, so 1000(a₁ + a₁₀₀₀)/2 = 250000 and the sum is 500.

There are n terms with sum ``total``. ``check`` builds the terms from the common ratio."""
from fractions import Fraction

PARAMS = {'n': 1000, 'total': 250000}
ANSWER = 500
VARIANTS = [{'n': 10}, {'total': 1000}, {'n': 25, 'total': 700}]


def solve(n, total):
    return Fraction(2 * total, n)


def check(n, total):
    # aₖ/(aₖ + k + 1) = r means aₖ = r(k + 1)/(1 − r), so all terms grow in step with r/(1 − r)
    r = Fraction(1, 3)
    trial = [r * (k + 1) / (1 - r) for k in range(1, n + 1)]
    assert len({a / (a + k + 1) for k, a in enumerate(trial, 1)}) == 1
    scale = total / sum(trial)
    return scale * (trial[0] + trial[-1])
