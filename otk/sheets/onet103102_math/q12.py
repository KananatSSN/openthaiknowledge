"""ข้อ 12 — Between 12 and 23 lie the primes 13, 17 and 19.

``check`` crosses out the multiples; n is the 23."""
PARAMS = {'n': 23}
ANSWER = (13, 17, 19)
VARIANTS = [{'n': 31}]


def solve(n=23):
    return tuple(k for k in range(13, n) if all(k % d for d in range(2, k)))


def check(n=23):
    left = set(range(2, n))
    for d in (2, 3, 5):
        left -= {d * k for k in range(2, n)}
    return tuple(sorted(k for k in left if k > 12))

