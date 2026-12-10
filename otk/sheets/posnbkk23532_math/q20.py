"""ข้อ 20 — 2^1024 + 1 = 2^(2^10) + 1 is the Fermat number F₁₀, and 2^(2^m) − 1 = F₀F₁⋯F_(m−1), so F₁₀ divides it first at m = 11.

The answer is the least m for 2^(2^e) + 1 (e = 10). ``check`` reduces 2^(2^m) modulo the divisor."""

PARAMS = {'e': 10}
ANSWER = 11
VARIANTS = [{'e': 3}, {'e': 5}, {'e': 7}]


def solve(e=10):
    return e + 1


def check(e=10):
    Fe = 2 ** (2 ** e) + 1
    m = 1
    while pow(2, 2 ** m, Fe) != 1:
        m += 1
    return m
