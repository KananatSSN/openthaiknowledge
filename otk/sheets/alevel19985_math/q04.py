"""ข้อ 4 — x² − 2x + 2 = (x − 1)² + 1 ≥ 1, so the domain is ℝ and the range is y ≥ 1.

``check`` samples the function."""
import math

PARAMS = {'b': -2, 'c': 2}
ANSWER = 'โดเมน ℝ เรนจ์ y ≥ 1'
VARIANTS = [{'b': -4, 'c': 8}, {'c': 10}, {'b': -6, 'c': 25}]


def solve(b=-2, c=2):
    low = c - b * b / 4
    assert low > 0
    return f'โดเมน ℝ เรนจ์ y ≥ {math.sqrt(low):g}'


def check(b=-2, c=2):
    y = [x * x + b * x + c for x in (i / 100 for i in range(-3000, 3001))]
    assert min(y) > 0
    return f'โดเมน ℝ เรนจ์ y ≥ {round(math.sqrt(min(y)), 9):g}'
