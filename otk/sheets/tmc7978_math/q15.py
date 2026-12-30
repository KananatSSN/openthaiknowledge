"""ข้อ 15 — 1023999919 = 32000² − 9² = 31991 · 32009, so q = 32009 and only the 2 occurs.

``check`` divides by the odd numbers; n is the 1023999919."""
from math import isqrt

PARAMS = {'n': 1023999919}
ANSWER = (2,)
VARIANTS = [{'n': 8633}]


def solve(n=1023999919):
    a = isqrt(n - 1) + 1
    while isqrt(a * a - n) ** 2 != a * a - n:
        a += 1
    q = a + isqrt(a * a - n)
    return tuple(d for d in (1, 2, 4, 5, 8) if str(d) in str(q))


def check(n=1023999919):
    p = 3
    while n % p:
        p += 2
    q = n // p
    assert all(q % d for d in range(2, isqrt(q) + 1))
    return tuple(d for d in (1, 2, 4, 5, 8) if d in set(map(int, str(q))))

