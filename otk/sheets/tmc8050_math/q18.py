"""ข้อ 18 — 999,973 = 100³ − 3³ and 7,999,973 = 200³ − 3³ and 1,000,001 = 100³ + 1 factor, 999,991 = 17 · 58,823: 999,983 is left.

``check`` uses the strong test with the bases 2, 3, 5, 7; the list of numbers is the parameter."""
PARAMS = {'numbers': (999973, 999983, 999991, 1000001, 7999973)}
ANSWER = 999983
VARIANTS = [{'numbers': (999973, 999979, 999981, 999985, 999987)}]


def solve(numbers=(999973, 999983, 999991, 1000001, 7999973)):
    primes = [n for n in numbers if all(n % d for d in range(2, int(n ** 0.5) + 1))]
    assert len(primes) == 1
    return primes[0]


def check(numbers=(999973, 999983, 999991, 1000001, 7999973)):
    def strong(n, base):
        d, s = n - 1, 0
        while d % 2 == 0:
            d //= 2
            s += 1
        x = pow(base, d, n)
        if x in (1, n - 1):
            return True
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                return True
        return False
    left = [n for n in numbers if n % 2 and all(strong(n, b) for b in (2, 3, 5, 7))]
    assert len(left) == 1
    return left[0]
