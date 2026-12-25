"""ข้อ 28 — (a + 11)² = a(a + 2 + p) gives p = 20 + 121/a: a = 11 (p = 31) or a = −121 (p = 19).

``k`` is the 10; primes are positive. The answer is the values of a in order. ``check`` tries all a and p."""
PARAMS = {'k': 10}
ANSWER = (-121, 11)
VARIANTS = [{'k': 4}, {'k': 1}, {'k': 6}]


def solve(k):
    prime = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
    s = (k + 1) ** 2
    return tuple(a for a in range(-s, s + 1) if a and s % a == 0 and prime(2 * k + s // a))


def check(k):
    top = 2 * k + (k + 1) ** 2
    primes = [n for n in range(2, top + 1) if sum(n % d == 0 for d in range(1, n + 1)) == 2]
    return tuple(a for a in range(-top, top + 1) if a and any((a + 1 + k) ** 2 == a * (a + 2 + p) for p in primes))
