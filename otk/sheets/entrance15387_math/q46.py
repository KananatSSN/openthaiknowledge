"""ข้อ 46 — 51 odd numbers add to 51², and 50 powers of 2 add to 2⁵⁰ − 1.

``check`` writes the terms out."""
PARAMS = {'n': 101}
ANSWER = 51 ** 2 + 2 ** 50 - 1
VARIANTS = [{'n': 11}, {'n': 20}]


def solve(n=101):
    return ((n + 1) // 2) ** 2 + 2 ** (n // 2) - 1


def check(n=101):
    a = [None, 1, 1]
    for i in range(3, n + 1):
        a.append(a[i - 2] + 2 if i % 2 else 2 * a[i - 2])
    return sum(a[1:])
