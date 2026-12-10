"""ข้อ 17 — the sum is even when both numbers are odd or both even: 4 × 4 + 4 × 4 = 32 of the 64 pairs.

The answer is the count. ``check`` lists every pair."""

PARAMS = {'n': 8}
ANSWER = 32
VARIANTS = [{'n': 6}, {'n': 7}, {'n': 10}]


def solve(n=8):
    odd = (n + 1) // 2
    even = n // 2
    return odd * odd + even * even


def check(n=8):
    return sum(1 for a in range(1, n + 1) for b in range(1, n + 1) if (a + b) % 2 == 0)
