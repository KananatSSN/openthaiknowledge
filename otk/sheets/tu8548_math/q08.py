"""ข้อ 8 — 2²⁵⁶⁵ + 3²⁵⁶⁴ + 5²⁵⁶³ ≡ 4 + 1 + 6 ≡ 4 (mod 7), so ก (remainder 2) fails; the x⁴ coefficient of (1 − x)³(1 + 2x)² is 8, so
ข holds: option 2.

The answer is the option. ``solve`` uses modular powers and polynomial multiplication; ``check`` uses exponent cycles mod 6 and
binomial sums."""

PARAMS = {'ex': (2565, 2564, 2563), 'r': 2, 'coef': 8}
ANSWER = 2
VARIANTS = [{'r': 4}, {'coef': 7}, {'r': 4, 'coef': 8, 'ex': (2565, 2564, 2563)}]
NOTE = 'The third variant repeats the printed exponents with a remainder claim that holds.'


def solve(ex=(2565, 2564, 2563), r=2, coef=8):
    rem = (pow(2, ex[0], 7) + pow(3, ex[1], 7) + pow(5, ex[2], 7)) % 7
    p = [1]
    for f in ([1, -1], [1, -1], [1, -1], [1, 2], [1, 2]):
        q = [0] * (len(p) + 1)
        for i, a in enumerate(p):
            for j, b in enumerate(f):
                q[i + j] += a * b
        p = q
    g1, g2 = rem == r, p[4] == coef
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]


def check(ex=(2565, 2564, 2563), r=2, coef=8):
    import math
    cyc = lambda b, e: (b ** (e % 6)) % 7
    rem = (cyc(2, ex[0]) + cyc(3, ex[1]) + cyc(5, ex[2])) % 7
    c4 = sum(math.comb(3, i) * (-1) ** i * math.comb(2, 4 - i) * 2 ** (4 - i) for i in range(0, 4) if 0 <= 4 - i <= 2)
    g1, g2 = rem == r, c4 == coef
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]
