"""ข้อ 30 — with t = ⁴√3: B = t + 1/t and A − B + C = (3 − t⁴)/(t(t² + 1)) = 0.

3 under the roots is ``n``; the multipliers 2 and 3 stay. ``check`` evaluates as printed."""
import math

PARAMS = {'n': 3}
ANSWER = 0
VARIANTS = [{'n': 2}, {'n': 5}, {'n': 16}]


def solve(n):
    t = n ** 0.25
    # A = 2/t − t, C = 2/(t³ + t) + 3/t³ and 3/t³ = 3t/n
    return (1 - t ** 4 + 2) / (t * (t * t + 1)) + 3 * t / n - t


def check(n):
    r, q = math.sqrt(n), n ** 0.25
    A = 2 / q - q
    B = (r - 1 / r) / (q - math.sqrt(1 / r))
    C = 2 / (r * (q + 1 / math.sqrt(r))) + 3 / (n ** 3) ** 0.25
    return A - B + C
