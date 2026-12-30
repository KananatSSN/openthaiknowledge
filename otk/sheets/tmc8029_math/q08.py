"""ข้อ 8 — a divides 20250000 and is greater than 2024, so a = 2025, and 20242025 = 9996 · 2025 + 125.

``check`` tries the divisors in turn; n is the 20242025."""
PARAMS = {'n': 20242025}
ANSWER = 125
VARIANTS = [{'n': 20262027}]


def solve(n=20242025):
    a = 2025
    while 20250000 % a:
        a += 1
    return n % a


def check(n=20242025):
    a = 1
    while 20252024 % a != 2024:
        a += 1
    return n - n // a * a

