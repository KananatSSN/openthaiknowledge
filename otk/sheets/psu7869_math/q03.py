"""ข้อ 3 — 36 = 2·2·3·3 and 48 = 2·2·2·2·3 share 2·2·3 = 12 (option 2).

The answer is the HCF. ``solve`` takes the common prime factors; ``check`` uses gcd."""

PARAMS = {'a': 36, 'b': 48}
ANSWER = 12
VARIANTS = [{'b': 54}, {'a': 60}, {'a': 84, 'b': 126}]


def solve(a=36, b=48):
    out, p, x, y = 1, 2, a, b
    while p <= min(x, y):
        while x % p == 0 and y % p == 0:
            out *= p
            x //= p
            y //= p
        while x % p == 0:
            x //= p
        p += 1
    return out


def check(a=36, b=48):
    from math import gcd
    return gcd(a, b)
