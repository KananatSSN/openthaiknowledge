"""ข้อ 6 — τ(2⁴·6⁷) = τ(2¹¹3⁷) = 12·8 = 96.

The answer is the count. ``check`` counts divisors of N by trial (pairs d, N/d up to √N).
"""

PARAMS = {"a": 4, "b": 7}
ANSWER = 96
VARIANTS = [{"a": 0, "b": 1}, {"a": 2, "b": 3}, {"a": 5, "b": 2}]


def solve(a=4, b=7):
    return (a + b + 1) * (b + 1)


def check(a=4, b=7):
    N = 2 ** a * 6 ** b
    count, d = 0, 1
    while d * d <= N:
        if N % d == 0:
            count += 1 if d * d == N else 2
        d += 1
    return count
