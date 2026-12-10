"""ข้อ 26 — the largest two-digit number whose digits add to 10 is 91.

The answer is the largest two-digit number with digit sum s. ``check`` counts down from 99."""

PARAMS = {'s': 10}
ANSWER = 91
VARIANTS = [{'s': 12}, {'s': 5}, {'s': 17}]


def solve(s=10):
    t = min(9, s - 0)
    return 10 * t + (s - t) if 0 <= s - t <= 9 else None


def check(s=10):
    for n in range(99, 9, -1):
        if n // 10 + n % 10 == s:
            return n
    return None
