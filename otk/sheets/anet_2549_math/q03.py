"""ข้อ 3 — term k is C(55, k)·2^((55 − k)/5)·3^(k/10): k must be a multiple of 10, and then 55 − k is one of 5. 0, 10, …, 50: 6 terms.

``n`` is the 55. ``check`` tests every term."""
PARAMS = {'n': 55}
ANSWER = 6
VARIANTS = [{'n': 40}, {'n': 57}, {'n': 100}]


def solve(n):
    return n // 10 + 1 if n % 5 == 0 else 0


def check(n):
    return sum((n - k) % 5 == 0 and k % 10 == 0 for k in range(n + 1))
