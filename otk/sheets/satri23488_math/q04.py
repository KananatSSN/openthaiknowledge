"""ข้อ 4 — n divides 155 and 93, so n = ห.ร.ม. = 31 (more than the remainders); digit sum 4.

The answer is n's digit sum. ``check`` tries every n."""

PARAMS = {'a': (156, 1), 'b': (95, 2)}
ANSWER = 4
VARIANTS = [{'b': (125, 1)}, {'a': (181, 1)}, {'a': (100, 4), 'b': (76, 4)}]


def solve(a=(156, 1), b=(95, 2)):
    import math
    n = math.gcd(a[0] - a[1], b[0] - b[1])
    return sum(int(c) for c in str(n))


def check(a=(156, 1), b=(95, 2)):
    n = max(n for n in range(1, max(a[0], b[0])) if a[0] % n == a[1] and b[0] % n == b[1])
    return sum(int(c) for c in str(n))
