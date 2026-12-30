"""ข้อ 11 — Every term is 8 · 10ᵏ − 3, and only 80 is not divisible by 32.

``check`` adds the eight numbers; n is the number of terms."""
PARAMS = {'n': 8}
ANSWER = 24
VARIANTS = [{'n': 5}]


def solve(n=8):
    return (80 - 3 * n) % 32


def check(n=8):
    return sum(int('7' + '9' * (k - 1) + '7') for k in range(1, n + 1)) % 32

