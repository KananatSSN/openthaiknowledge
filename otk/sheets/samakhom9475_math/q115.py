"""ข้อ 115 — 1996 = 1 + 3 · 665, so the sum is 3(1 + 2 + … + 665) = 664,335.

``check`` adds the terms; n is the number of terms."""
PARAMS = {'n': 1996}
ANSWER = 664335
VARIANTS = [{'n': 2000}]


def solve(n=1996):
    full, rest = divmod(n - 1, 3)
    return 3 * full * (full + 1) // 2 + rest * (full + 1)


def check(n=1996):
    terms, value = [0], 1
    while len(terms) < n:
        terms += [value] * 3
        value += 1
    return sum(terms[:n])
