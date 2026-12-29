"""ข้อ 11 — f⁻¹(x) = 2 + log₃x on [1, 9]; x² must lie there too, so u = log₃x ∈ [0, 1] and F = u² + 2u + 2 ∈ [2, 5].

``check`` evaluates F over its domain."""
from math import log

PARAMS = {'top': 4}
ANSWER = '[2, 5]'
VARIANTS = [{'top': 6}]


def solve(top=4):
    u = (top - 2) // 2
    return f'[2, {u * u + 2 * u + 2}]'


def check(top=4):
    high = 3 ** (top - 2)

    def inverse(x):
        return 2 + log(x) / log(3)
    values = []
    for k in range(20001):
        x = 1 + (high - 1) * k / 20000
        if x * x <= high * (1 + 1e-12):
            values.append(inverse(x) ** 2 - inverse(x * x))
    return f'[{round(min(values), 2):g}, {round(max(values), 2):g}]'
