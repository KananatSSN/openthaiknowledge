"""ข้อ 7 — t = a + 1/a satisfies t³ − 3t = 18, so t = 3; sₖ = aᵏ + a⁻ᵏ runs 3, 7, 18, 47, 123, 322, 843 and s₂ + s₅ + s₆ + s₇ = 1295.

The answer is the sum for a³ + 1/a³ = c. ``check`` takes a numerically and adds the powers."""

PARAMS = {'c': 18, 'ks': (2, 5, 6, 7)}
ANSWER = 1295
VARIANTS = [{'c': 52}, {'ks': (1, 2, 3)}, {'c': 110, 'ks': (2, 4)}]
TOL = 1e-9


def solve(c=18, ks=(2, 5, 6, 7)):
    t = 1
    while t ** 3 - 3 * t != c:
        t += 1
        assert t < 100
    s = [2, t]
    for _ in range(max(ks)):
        s.append(t * s[-1] - s[-2])
    return sum(s[k] for k in ks)


def check(c=18, ks=(2, 5, 6, 7)):
    import math
    lo, hi = 2.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m ** 3 - 3 * m < c else (lo, m)
    a = (lo + math.sqrt(lo * lo - 4)) / 2
    v = sum(a ** k + a ** -k for k in ks)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
