"""ข้อ 5 — z + w = 2 + 2i, (2 + 2i)² = 8i and (8i)¹⁰¹⁰ = −2³⁰³⁰, which is none of A–D.

``check`` multiplies with whole numbers and compares with the options; k is the power."""
PARAMS = {'k': 2020}
ANSWER = 'ไม่มี'
VARIANTS = [{'k': 0}]


def solve(k=2020):
    # |2 + 2i|^k = 2^(3k/2) equals one of the sizes 2^k, 2^(k/2), 2^(k/4) only for k = 0
    return 'ไม่มี' if k else 'A, B, C'


def check(k=2020):
    a, b = 1, 0
    for _ in range(k):
        a, b = 2 * a - 2 * b, 2 * a + 2 * b
    options = {'A': (2 ** k, 0), 'B': (2 ** (k // 2), 0), 'C': (2 ** (k // 4), 0), 'D': (2 ** (k // 2), 2 ** (k // 2))}
    return ', '.join(n for n, v in options.items() if v == (a, b)) or 'ไม่มี'
