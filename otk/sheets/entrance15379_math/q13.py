"""ข้อ 13 — 0 is even, 2 is an even prime and √2 squares to 2: p and r true, q false.

``check`` settles the three facts by looking for examples."""
PARAMS = {'ask': False}
ANSWER = '3'
VARIANTS = [{'ask': True}]


def _options(p, q, r):
    return (not (p and q) or r, p and r and not q, not r or (p and q), not q or (p and r))


def solve(ask=False):
    return ', '.join(str(i) for i, v in enumerate(_options(True, False, True), 1) if v == ask)


def check(ask=False):
    primes = [n for n in range(2, 60) if all(n % d for d in range(2, n))]
    p = 0 % 2 == 0
    q = all(n % 2 for n in primes)
    # a square root of a whole number that is no whole number is irrational
    r = any(all(k * k != n for k in range(n + 1)) for n in range(1, 10))
    return ', '.join(str(i) for i, v in enumerate(_options(p, q, r), 1) if v == ask)
