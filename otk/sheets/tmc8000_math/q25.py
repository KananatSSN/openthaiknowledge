"""ข้อ 25 — 8 = 3² − 1, so the product is 3⁶⁴ − 1 and the number is 3⁶⁴ with 65 divisors.

``check`` multiplies out and divides by 3; k is the last exponent 32."""
PARAMS = {'k': 32}
ANSWER = 65
VARIANTS = [{'k': 16}]


def solve(k=32):
    return 2 * k + 1


def check(k=32):
    n, e = 8, 2
    while e <= k:
        n *= 3 ** e + 1
        e *= 2
    n, count = n + 1, 1
    while n % 3 == 0:
        n //= 3
        count += 1
    assert n == 1
    return count
