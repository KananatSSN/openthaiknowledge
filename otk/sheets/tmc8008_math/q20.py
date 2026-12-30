"""ข้อ 20 — 24²⁴ and 26²⁶ both leave 76, and 25²⁵ leaves 25: p > q but p = r, so none of A to D is right.

The answer is the option letter; ``check`` multiplies step by step; e is the exponent of 24."""
PARAMS = {'e': 24}
ANSWER = 'E'
VARIANTS = [{'e': 25}]


def letter(p, q, r):
    if p in (q, r):
        return 'E'
    return {(True, True): 'A', (True, False): 'B', (False, False): 'C', (False, True): 'D'}[p < q, p < r]


def solve(e=24):
    # 24² = 576: 24 to an even power ends in 76, to an odd power in 24; 26ⁿ has a period of 5 from n = 2
    return letter(76 if e % 2 == 0 else 24, 25, 26 ** 6 % 100)


def check(e=24):
    out = []
    for base, k in ((24, e), (25, 25), (26, 26)):
        v = 1
        for _ in range(k):
            v = v * base % 100
        out.append(v)
    return letter(*out)

