"""ข้อ 27 — 10000 = 2⁴ · 5⁴ has 25 divisors in pairs with the product 10000, so the product is 100²⁵ = 10⁵⁰ with 51 digits.

``check`` multiplies the divisors; n is the 10000."""
PARAMS = {'n': 10000}
ANSWER = 51
VARIANTS = [{'n': 100}]


def solve(n=10000):
    zeros = len(str(n)) - 1
    return zeros * (zeros + 1) ** 2 // 2 + 1


def check(n=10000):
    p = 1
    for d in range(1, n + 1):
        if n % d == 0:
            p *= d
    return len(str(p))

