"""ข้อ 3 — n = 60t with gcd(t, 3) = 1 and lcm = 180t square forces t = 5u² with 3 ∤ u; 300u² ≤ 2026 gives n = 300, 1200: sum 1500.

The answer is the sum of n ≤ L with gcd(n, M) = G and lcm(n, M) a square. ``solve`` uses the squarefree kernel; ``check`` scans n."""

PARAMS = {'M': 180, 'G': 60, 'L': 2026}
ANSWER = 1500
VARIANTS = [{'L': 10000}, {'M': 72, 'G': 24, 'L': 5000}, {'M': 200, 'G': 40, 'L': 20000}]


def solve(M=180, G=60, L=2026):
    import math
    m = M // G
    s, x, f = 1, M, 2
    while f * f <= x:
        e = 0
        while x % f == 0:
            x //= f
            e += 1
        if e % 2:
            s *= f
        f += 1
    s *= x
    if math.gcd(s, m) > 1:
        return 0
    tot, u = 0, 1
    while G * s * u * u <= L:
        if math.gcd(u, m) == 1:
            tot += G * s * u * u
        u += 1
    return tot


def check(M=180, G=60, L=2026):
    import math
    tot = 0
    for n in range(1, L + 1):
        if math.gcd(n, M) == G:
            lc = n * M // G
            if math.isqrt(lc) ** 2 == lc:
                tot += n
    return tot
