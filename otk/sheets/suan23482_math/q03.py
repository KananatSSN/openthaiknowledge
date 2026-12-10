"""ข้อ 3 — P = ค.ร.น.(123, 93) + 5 = 3818 = 2 × 23 × 83; its primes add to 108.

The answer is the sum of P's prime factors. ``check`` searches P and factors by trial division."""

PARAMS = {'a': 123, 'b': 93, 'r': 5}
ANSWER = 108
VARIANTS = [{'r': 7}, {'b': 87}, {'a': 100, 'b': 60, 'r': 1}]


def solve(a=123, b=93, r=5):
    import math
    P = math.lcm(a, b) + r
    s, p, m = 0, 2, P
    while m > 1:
        if m % p == 0:
            s += p
            while m % p == 0:
                m //= p
        p += 1
    return s


def check(a=123, b=93, r=5):
    P = next(p for p in range(r + 1, 10 ** 7) if p % a == r and p % b == r)
    primes = [q for q in range(2, P + 1) if P % q == 0 and all(q % k for k in range(2, int(q ** 0.5) + 1))]
    return sum(primes)
