"""ข้อ 3 — 2568 = 2³ · 3 · 107, so n = 107 with digit sum 8.

``check`` multiplies until the number divides; N is the 2568."""
PARAMS = {'N': 2568}
ANSWER = 8
VARIANTS = [{'N': 2569}]


def solve(N=2568):
    # largest prime factor (it occurs once and is far above the others)
    p, m = 2, N
    while p * p <= m:
        if m % p == 0:
            m //= p
        else:
            p += 1
    return sum(int(d) for d in str(m))


def check(N=2568):
    n, r = 1, 1 % N
    while r:
        n += 1
        r = r * n % N
    return sum(int(d) for d in str(n))
