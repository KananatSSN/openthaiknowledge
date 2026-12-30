"""ข้อ 19 — The largest prime below 100 is 97, so k = 98 or 99.

``check`` multiplies the primes for every k; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 2
VARIANTS = [{'n': 90}]


def solve(n=100):
    p = n - 1
    while any(p % d == 0 for d in range(2, p)):
        p -= 1
    return n - 1 - p


def check(n=100):
    def Q(m):
        out = 1
        for p in range(2, m):
            if sum(p % d == 0 for d in range(1, p + 1)) == 2:
                out *= p
        return out
    return sum(Q(k) == Q(n) for k in range(3, n))
