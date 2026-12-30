"""ข้อ 1 — 729 = 3⁶, so the fifth root is 3 · ⁵√3.

``check`` compares the options as numbers; n is the number under the root."""
PARAMS = {'n': 729}
ANSWER = (3, 3)
VARIANTS = [{'n': 2187}]


def solve(n=729):
    k = max(k for k in range(1, 10) if n % k ** 5 == 0)
    return (k, n // k ** 5)


def check(n=729):
    for a, b in ((3, 3), (2, 9), (2, 3), (3, 9), (9, 3)):
        if abs(a * b ** 0.2 - n ** 0.2) < 1e-9:
            return (a, b)

