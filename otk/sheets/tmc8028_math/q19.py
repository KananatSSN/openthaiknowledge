"""ข้อ 19 — (a + 1)(b + 1) = 2026 = 2 · 1013, so the numbers are 1 and 1012 with the difference 1011 = 3 · 337.

``check`` tries all pairs; n is the 2025."""
PARAMS = {'n': 2025}
ANSWER = 3
VARIANTS = [{'n': 2018}]


def letter(diffs):
    found = tuple(p for p in (3, 5, 7, 11, 13) if all(d % p == 0 for d in diffs))
    return found[0] if len(found) == 1 else found


def solve(n=2025):
    m = n + 1
    return letter([m // d - d for d in range(2, m) if m % d == 0 and d * d <= m])


def check(n=2025):
    return letter([b - a for a in range(1, 50) for b in range(a, n) if a + b + a * b == n])

