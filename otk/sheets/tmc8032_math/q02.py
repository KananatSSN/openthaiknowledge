"""ข้อ 2 — x = 5^(5⁵/5) = 5^(5⁴), so 5x = 5^(5⁴ + 1). The answer is the exponent, 626.

``check`` takes the fifth root of the whole number; b is the base."""
PARAMS = {'b': 5}
ANSWER = 626
VARIANTS = [{'b': 3}]


def solve(b=5):
    return b ** (b - 1) + 1


def check(b=5):
    big = b ** (b ** b)
    lo, hi = 0, big
    if b == 5:
        hi = 1 << (big.bit_length() // 5 + 2)
    while lo < hi:
        x = (lo + hi) // 2
        if x ** b < big:
            lo = x + 1
        else:
            hi = x
    assert lo ** b == big
    v, e = b * lo, 0
    while v > 1:
        v //= b
        e += 1
    return e
