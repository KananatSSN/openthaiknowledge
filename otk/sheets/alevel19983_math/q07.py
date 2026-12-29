"""ข้อ 7 — With u = log₀.₀₁(x − 1) the inequality is u < u/2, so u < 0 and x > 2: a subset of (1, ∞).

``s`` is the 1 in x − 1. The answer lists the options that contain the solution set.
``check`` samples x."""
import math

PARAMS = {'s': 1}
ANSWER = '(1, ∞)'
VARIANTS = [{'s': 0}, {'s': 10}, {'s': -5}]
OPTIONS = {'(−∞, −2)': (-math.inf, -2), '(1, ∞)': (1, math.inf), '(1, 2)': (1, 2),
           '(10, ∞)': (10, math.inf), '(100, 10000)': (100, 10000)}


def solve(s=1):
    return ', '.join(o for o, (a, b) in OPTIONS.items() if a <= s + 1 and b == math.inf) or 'ไม่มี'


def check(s=1):
    xs = [s + k / 100 for k in range(1, 3000)] + [s + 10.0 ** k for k in range(2, 9)]
    sol = [x for x in xs if math.log(x - s) / math.log(0.01) < math.log(x - s) / math.log(0.0001) - 1e-12]
    return ', '.join(o for o, (a, b) in OPTIONS.items() if all(a < x < b for x in sol)) or 'ไม่มี'
