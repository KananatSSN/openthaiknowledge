"""ข้อ 1 — √(20 − 2n) is whole when 20 − 2n is 0, 4 or 16: n = 10, 8, 2.

The answer is the n in order. ``solve`` runs over the even squares; ``check`` tests every n."""

PARAMS = {'a': 20, 'b': 2}
ANSWER = (2, 8, 10)
VARIANTS = [{'a': 50}, {'a': 30, 'b': 3}, {'a': 36, 'b': 4}]


def solve(a=20, b=2):
    out = set()
    k = 0
    while k * k <= a:
        if (a - k * k) % b == 0 and a - k * k > 0 or (k * k == a and a % b == 0 and False):
            out.add((a - k * k) // b)
        if k * k == a:
            out.add(a // b) if a % b == 0 else None
        k += 1
    return tuple(sorted(n for n in out if n > 0))


def check(a=20, b=2):
    import math
    return tuple(n for n in range(1, a // b + 1) if math.isqrt(a - b * n) ** 2 == a - b * n)
