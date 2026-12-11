"""ข้อ 20 — Sₙ = 3ⁿ − 1 = 6560 gives 3ⁿ = 6561, n = 8, and the 16th term is 2 · 3¹⁵.

The answer is a₂ₙ. ``check`` adds terms until the sum is reached."""

PARAMS = {'a': 2, 'r': 3, 'S': 6560}
ANSWER = 2 * 3 ** 15
VARIANTS = [{'S': 80}, {'a': 1, 'r': 2, 'S': 1023}, {'a': 5, 'r': 4, 'S': 425}]


def solve(a=2, r=3, S=6560):
    t = S * (r - 1) // a + 1                          # rⁿ
    n = 0
    while r ** n < t:
        n += 1
    assert r ** n == t
    return a * r ** (2 * n - 1)


def check(a=2, r=3, S=6560):
    total, terms = 0, []
    while total < S:
        terms.append(a * r ** len(terms))
        total += terms[-1]
    assert total == S
    n = len(terms)
    return a * r ** (2 * n - 1)
