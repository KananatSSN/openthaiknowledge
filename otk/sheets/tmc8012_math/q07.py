"""ข้อ 7 — n = 1 + 8 + 24 + 64 + 160 + 384 = 641, and 2564 = 4 · 641.

``check`` halves the product to find n; last is the number of factors."""
PARAMS = {'last': 6}
ANSWER = 2564
VARIANTS = [{'last': 5}]


def solve(last=6):
    # n = 257 for five factors: no multiple among the options
    n = 1 + sum(k * 2 ** k for k in range(2, last + 1))
    return next((v for v in range(2562, 2567) if v % n == 0), 0)


def check(last=6):
    product = 2
    for k in range(2, last + 1):
        product *= (2 ** k) ** (2 ** k)
    n = product.bit_length() - 1
    assert product == 1 << n
    good = [v for v in range(2562, 2567) if v % n == 0]
    return good[0] if good else 0
