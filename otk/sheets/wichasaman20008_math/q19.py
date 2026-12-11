"""ข้อ 19 — 2 log_(1/4)(x + 2) = log_(1/2)(x + 2), so the left side is log_(1/2)[(x + 1)(x + 2)/(9x − 3)] ≤ 0, i.e.
(x + 1)(x + 2) ≥ 9x − 3 > 0: x² − 6x + 5 ≥ 0 with x > 1/3. That is (1/3, 1] ∪ [5, ∞): integers 1, 5, …, 10 — seven.

(x + p), (x + q), (rx + s) in place of x + 1, x + 2, 9x − 3; integers in [−R, R]. ``check`` evaluates the original
logarithms at each integer."""
import math

PARAMS = {'p': 1, 'q': 2, 'r': 9, 's': -3, 'R': 10}
ANSWER = 7
VARIANTS = [{'r': 6, 's': 0}, {'p': 0, 'q': 3, 'r': 5, 's': 1}, {'R': 4}]


def solve(p=1, q=2, r=9, s=-3, R=10):
    count = 0
    for x in range(-R, R + 1):
        if x + p > 0 and x + q > 0 and r * x + s > 0 and (x + p) * (x + q) >= r * x + s:
            count += 1
    return count


def check(p=1, q=2, r=9, s=-3, R=10):
    lg = lambda base, v: math.log(v) / math.log(base)
    count = 0
    for x in range(-R, R + 1):
        try:
            val = lg(0.5, x + p) + 2 * lg(0.25, x + q) - lg(0.5, r * x + s)
        except ValueError:
            continue
        count += val <= 1e-12
    return count
