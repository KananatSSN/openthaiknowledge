"""ข้อ 11 — the left side is (2x − 1) − (x + 3) = x − 4, so x − 4 = √(x + 26): x² − 9x − 10 = 0 and x ≥ 4 leaves x = 10.

The answer is the sum of the solutions. ``c`` from √(x + c). ``check`` scans the original equation."""

PARAMS = {'c': 26}
ANSWER = 10
VARIANTS = [{'c': 2}, {'c': 50}, {'c': 14}]


def solve(c=26):
    import math
    # (x − 4)² = x + c, x ≥ 4, x ≥ 1/2
    d = 81 - 4 * (16 - c)
    out = [x for x in ((9 + math.sqrt(d)) / 2, (9 - math.sqrt(d)) / 2) if x >= 4]
    s = sum(out)
    return int(round(s)) if abs(s - round(s)) < 1e-9 else s


def check(c=26):
    import math
    f = lambda x: (math.sqrt(2 * x - 1) + math.sqrt(x + 3)) * (math.sqrt(2 * x - 1) - math.sqrt(x + 3)) - math.sqrt(x + c)
    xs = [0.50013 + i * 0.001 for i in range(200000)]
    out = []
    for lo, hi in zip(xs, xs[1:]):
        if (f(lo) > 0) != (f(hi) > 0):
            for _ in range(80):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
            out.append(lo)
    s = sum(out)
    return int(round(s)) if abs(s - round(s)) < 1e-6 else s
