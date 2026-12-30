"""ข้อ 25 — The larger root is 2²⁰, so a = 2²⁰ − 1 = 3 · 5² · 11 · 31 · 41 and the largest prime is 41.

``check`` finds a by bisection and factors it; n is the 19, with 2n + 1 in the place of 39."""
PARAMS = {'n': 19}
ANSWER = 41
VARIANTS = [{'n': 10}]


def solve(n=19):
    # x² − 2ⁿx − 2^(2n + 1) = (x − 2^(n + 1))(x + 2ⁿ)
    a = 2 ** (n + 1) - 1
    return max(p for p in range(2, a + 1) if a % p == 0 and all(p % d for d in range(2, int(p ** 0.5) + 1)))


def check(n=19):
    lo, hi = 0, 2 ** (n + 5)
    while hi - lo > 1:
        m = (lo + hi) // 2
        lo, hi = (m, hi) if m * m - 2 ** n * m - 2 ** (2 * n + 1) < 0 else (lo, m)
    best, p = 1, 2
    while lo > 1:
        while lo % p == 0:
            lo //= p
            best = p
        p += 1
    return best
