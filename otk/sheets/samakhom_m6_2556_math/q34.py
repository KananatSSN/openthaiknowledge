"""ข้อ 34 — a₂ₙ₋₁ = xₙ² and a₂ₙ = xₙxₙ₊₁ with x arithmetic; the sum is 1/d = 2012, so a₂₀₁₃ = (1 + 1006/2012)² = 2.25.

``s`` and ``n`` are the 2012 and 2013. ``check`` follows the two rules from a₂ = 1 + 1/s and adds the reciprocals."""
from fractions import Fraction

PARAMS = {'s': 2012, 'n': 2013}
ANSWER = Fraction(9, 4)
VARIANTS = [{'s': 1, 'n': 5}, {'s': 10, 'n': 21}, {'s': 6, 'n': 13}]


def solve(s, n):
    return (1 + Fraction((n - 1) // 2, s)) ** 2


def check(s, n):
    odd, even = 1.0, 1 + 1 / s
    total, at, want = 0, {}, odd
    N = 200 * s
    for k in range(1, 2 * N + 1):                         # odd = a₂ₖ₋₁, even = a₂ₖ
        if 2 * k - 1 == n:
            want = odd
        total += 1 / even
        if k in (N, 2 * N):
            at[k] = total
        nxt = even * even / odd
        odd, even = nxt, 2 * nxt - even
    assert abs(2 * at[2 * N] - at[N] - s) < 1e-3 * s
    return want
