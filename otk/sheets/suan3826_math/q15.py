"""ข้อ 15 — with N = BCDEF, 10N + 1 = 3(100,000 + N) gives N = 42,857: B + C + D + E + F = 26.

The answer is the digit sum. Variants change the multiplier or the end digit. ``check`` tries every five-digit N."""

PARAMS = {'k': 3, 'd': 1, 'b': 10}
ANSWER = 26
VARIANTS = [{'k': 3, 'd': 2}, {'k': 3, 'd': 1, 'b': 7}, {'k': 2, 'd': 3, 'b': 9}]
NOTE = 'The printed item is base 10 with end digit 1; variants change the digit or pose it in base b (digit sum in that base).'


def solve(k=3, d=1, b=10):
    num = d * (k * b ** 5 - 1)
    assert num % (b - k) == 0
    N = num // (b - k)
    assert b ** 4 <= N < b ** 5
    s = 0
    while N:
        s, N = s + N % b, N // b
    return s


def check(k=3, d=1, b=10):
    for N in range(b ** 5):
        if b * N + d == k * (d * b ** 5 + N):
            s, n = 0, N
            for _ in range(5):
                s += n % b
                n //= b
            return s
    return None
