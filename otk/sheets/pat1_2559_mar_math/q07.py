"""ข้อ 7 — P is true for every x ≠ 0. For x < 1, Q is |2x − 1| < 3, which fails for −2 < x ≤ −1. So ก is true → true,
ข is false (stated true), ค is false ∨ false (stated false): ก and ค are right.

The universe is 0 < |x| < r and 3 is ``k`` (k > 1). ``check`` samples the universe."""
import math

PARAMS = {'r': 2, 'k': 3}
ANSWER = 'กค'
VARIANTS = [{'r': 1}, {'k': 5}, {'r': 4, 'k': 8}]


def solve(r, k):
    all_q = 2 * r + 1 <= k
    return 'กข' if all_q else 'กค'


def check(r, k):
    xs = [s * r * j / 400 for j in range(1, 400) for s in (1, -1)]
    P = [abs(abs(x) - x) / x <= 0 for x in xs]
    Q = [abs(x - math.sqrt((x - 1) ** 2)) < k for x in xs]
    first = not any(Q) or all(P)
    second = all(p and q for p, q in zip(P, Q))
    third = not any(P) or all(Q)
    return ''.join(n for n, t in zip('กขค', (first, second, not third)) if t)
