"""ข้อ 8 — 1 holds (2 + 3, 5 + 2, 6 + 5); 3 holds (4 + 25, 36 + 25, 9 + 4); 2 and 4 fail because x + x and x² + x² are not prime: 2.

``check`` tests all pairs; S is the universe."""
PARAMS = {'S': (2, 5, 6, 3)}
ANSWER = 2
VARIANTS = [{'S': (2, 6, 8)}]


def solve(S=(2, 5, 6, 3)):
    # 2x and 2x² are prime only for x = 1, so 2 and 4 fail in every set without 1
    primes = (2, 3, 5, 7, 11, 13, 17, 29, 37, 53, 61, 89)
    return sum(all(any(x ** k + y ** k in primes for y in S) for x in S) for k in (1, 2))


def check(S=(2, 5, 6, 3)):
    def prime(n):
        return n > 1 and all(n % d for d in range(2, n))
    return (all(any(prime(x + y) for y in S) for x in S) + any(all(prime(x + y) for y in S) for x in S)
            + all(any(prime(x * x + y * y) for y in S) for x in S) + any(all(prime(x * x + y * y) for y in S) for x in S))
