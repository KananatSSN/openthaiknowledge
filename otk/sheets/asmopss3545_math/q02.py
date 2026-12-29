"""ข้อ 2 — (1 + i)/(1 − i) = i and i²⁰²⁴ = 1, so (3 + 3i)⁸/324 = (18i)⁴/324 = 324 is left.

``check`` multiplies exactly in Gaussian integers."""
PARAMS = {'n': 2024}                            # exponent below; the one above is n + 8
ANSWER = 324
VARIANTS = [{'n': 2026}]


def solve(n=2024):
    return {0: 1, 2: -1}[n % 4] * 18 ** 4 // 324


def check(n=2024):
    def power(a, b, k):
        x, y = 1, 0
        for _ in range(k):
            x, y = x * a - y * b, x * b + y * a
        return x, y
    a, b = power(3, 3, n + 8)
    c, d = power(3, -3, n)
    c, d = 324 * c, 324 * d
    size = c * c + d * d
    assert b * c - a * d == 0 and (a * c + b * d) % size == 0
    return (a * c + b * d) // size
