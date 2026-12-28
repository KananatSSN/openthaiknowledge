"""ข้อ 47 — p = 7 gives 24 with 8 divisors, and larger primes give more; (49 + 1)/2 = 25 has 3 divisors.

``count`` is the 8. For p > 3, p² − 1 is a multiple of 24. ``check`` factorises instead of listing."""

PARAMS = {'count': 8}
ANSWER = 3
VARIANTS = [{'count': 6}, {'count': 12}, {'count': 16}]


def solve(count=8):
    def divisors(n):
        return sum(1 for d in range(1, n + 1) if n % d == 0)

    primes = [p for p in range(3, 120) if all(p % d for d in range(2, p))]
    p = max(p for p in primes if divisors((p * p - 1) // 2) == count)
    return divisors((p * p + 1) // 2)


def check(count=8):
    def tau(n):
        total, d = 1, 2
        while n > 1:
            k = 0
            while n % d == 0:
                n, k = n // d, k + 1
            total, d = total * (k + 1), d + 1
        return total

    odd = [p for p in range(3, 120) if tau(p) == 2]
    return tau((max(p for p in odd if tau((p * p - 1) // 2) == count) ** 2 + 1) // 2)
