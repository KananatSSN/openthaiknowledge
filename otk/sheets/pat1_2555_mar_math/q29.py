"""ข้อ 29 — the first equation holds at x = 0 and ½ (and not at −½ or ±1/√3). The second gives sin(arccos x − arcsin x) = 1 − 2x²
= 1 − x, so x = 0 or ½. A − B is empty and its power set has 1 member.

The √3 is √``t``. ``check`` scans both printed equations."""
import math

PARAMS = {'t': 3}
ANSWER = 1
VARIANTS = [{'t': 2}, {'t': 1}, {'t': 3.5}]


def fits(x, t):
    if abs(x) > 1 or t * x * x > 1 + 1e-12:
        return False
    y = max(-1.0, min(1.0, x * math.sqrt(t)))
    return abs(math.acos(x) - math.acos(y) - math.acos(math.sqrt(1 - x * x))) < 1e-7


def solve(t):
    # cos of both sides: x = √t·x·√(1 − x²) − |x|√(1 − t·x²), so x = 0 or 1 ± √(1 − tx²) = √t·√(1 − x²); squaring gives x² = 1 − t/4
    A = {x for x in (0.0, math.sqrt(1 - t / 4), -math.sqrt(1 - t / 4)) if fits(x, t)}
    return 2 ** sum(min(abs(x), abs(x - 0.5)) > 1e-9 for x in A)


def check(t):
    top = 1 / math.sqrt(t)
    f = lambda x: math.acos(x) - math.acos(max(-1, min(1, x * math.sqrt(t)))) - math.acos(math.sqrt(1 - x * x))
    g = lambda x: math.acos(x) - math.asin(x) - math.asin(1 - x)

    def roots(h, lo, hi):
        n, out = 20000, []
        xs = [lo + (hi - lo) * k / n for k in range(n + 1)]
        for a, b in zip(xs, xs[1:]):
            if abs(h(a)) < 1e-12:
                out.append(a)
            elif abs(h(b)) >= 1e-12 and h(a) * h(b) < 0:
                for _ in range(60):
                    m = (a + b) / 2
                    a, b = (m, b) if h(m) * h(a) > 0 else (a, m)
                out.append(a)
        return out + ([hi] if abs(h(hi)) < 1e-12 else [])
    A, B = roots(f, -top, 0) + roots(f, 1e-9, top), roots(g, 0, 1)
    A = [x for i, x in enumerate(A) if all(abs(x - y) > 1e-6 for y in A[:i])]
    return 2 ** sum(all(abs(x - y) > 1e-6 for y in B) for x in A)
