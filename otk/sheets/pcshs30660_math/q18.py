"""ข้อ 2.3 — the pattern says the sum of the first n Fibonacci squares is Fₙ·Fₙ₊₁: with a = 34, the sum is 34·55 = 1870.

The answer is the sum. ``n`` is the number of terms. ``check`` adds the squares."""

PARAMS = {'n': 9}
ANSWER = 1870
VARIANTS = [{'n': 12}, {'n': 5}, {'n': 15}]


def solve(n=9):
    f = [1, 1]
    while len(f) < n + 1:
        f.append(f[-1] + f[-2])
    return f[n - 1] * f[n]


def check(n=9):
    a, b, s = 1, 1, 0
    for _ in range(n):
        s += a * a
        a, b = b, a + b
    return s
