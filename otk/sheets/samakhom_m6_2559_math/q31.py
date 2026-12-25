"""ข้อ 31 — the determinant is pⁿ⁻¹(p + nk) = 672. The least k over all n is 8, with p = 2 and n = 5.

The wording fixes n first, but n is not given; the key takes the least over all n. ``v`` is the 672. ``check`` works determinants out."""
from fractions import Fraction

PARAMS = {'v': 672}
ANSWER = 8
VARIANTS = [{'v': 96}, {'v': 20}, {'v': 135}]


def primes(top):
    return [p for p in range(2, top) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def solve(v):
    out = []
    for p in primes(v):
        n = 2
        while p ** (n - 1) <= v:
            if v % p ** (n - 1) == 0:
                rest = v // p ** (n - 1) - p
                if rest > 0 and rest % n == 0:
                    out.append(rest // n)
            n += 1
    return min(out)


def check(v):
    def det(n, p, k):
        M = [[Fraction(k + p * (i == j)) for j in range(n)] for i in range(n)]
        out = 1
        for c in range(n):
            out *= M[c][c]                                # positive definite: no zero on the way
            for r in range(c + 1, n):
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
        return out
    pairs = [(n, p) for p in primes(int(v ** 0.5) + 2) for n in range(2, 12) if p ** n < v]
    k = 1
    while not any(det(n, p, k) == v for n, p in pairs):
        k += 1
    return k
