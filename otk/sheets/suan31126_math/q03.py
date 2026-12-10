"""ข้อ 3 — two-digit primes whose reversals are also prime: the largest product is 97 × 79 = 7663.

The answer is the largest product. ``check`` uses a sieve."""

PARAMS = {'base': 10}
ANSWER = 7663
VARIANTS = [{'base': 8}, {'base': 12}, {'base': 16}]
NOTE = 'Variants pose the puzzle in other bases.'


def solve(base=10):
    isp = lambda n: n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
    best = 0
    for a in range(1, base):
        for b in range(1, base):
            x, y = base * a + b, base * b + a
            if isp(x) and isp(y):
                best = max(best, x * y)
    return best


def check(base=10):
    N = base * base
    sv = [False, False] + [True] * (N - 2)
    for p in range(2, N):
        if sv[p]:
            for m in range(p * p, N, p):
                sv[m] = False
    rev = lambda n: (n % base) * base + n // base
    return max(n * rev(n) for n in range(base, N) if sv[n] and n % base and sv[rev(n)])
