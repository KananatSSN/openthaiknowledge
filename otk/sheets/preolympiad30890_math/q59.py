"""ข้อ 59 — (y − x)(y + x) = p makes y − x = 1, which is odd; the other statements fail for p = 3 or 5.

The answer lists what holds for every prime p < ``top``. ``check`` searches x and y."""
import math

PARAMS = {'top': 60}
ANSWER = 'ก'
VARIANTS = [{'top': 20}, {'top': 40}, {'top': 100}]


def solve(top=60):
    odd_primes = [p for p in range(3, top) if all(p % d for d in range(2, p))]
    rows = [((p - 1) // 2, (p + 1) // 2, p) for p in odd_primes]
    tests = {'ก': lambda x, y, p: (y - x) % 2 == 1, 'ข': lambda x, y, p: (y + x) % 2 == 0,
             'ค': lambda x, y, p: p * p > 10, 'ง': lambda x, y, p: math.isqrt(y) ** 2 == y}
    return ', '.join(k for k, t in tests.items() if all(t(*r) for r in rows))


def check(top=60):
    primes = [p for p in range(2, top) if sum(p % d == 0 for d in range(1, p + 1)) == 2]
    rows = [(x, y, y * y - x * x) for y in range(1, top) for x in range(1, y) if y * y - x * x in primes]
    keep = (all((y - x) % 2 for x, y, p in rows), all((y + x) % 2 == 0 for x, y, p in rows),
            all(p * p > 10 for x, y, p in rows), all(any(k * k == y for k in range(y + 1)) for x, y, p in rows))
    return ', '.join(k for k, t in zip('กขคง', keep) if t)
