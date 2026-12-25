"""ข้อ 30 — with r = √(x² − 4x − 1), (4 − r²)/(2 + r) = 2 − r, so 5·5ʳ + 25/5ʳ = 126: 5ʳ = 25 or 1/5, and r ≥ 0 leaves r = 2.
x² − 4x − 5 = 0 has the sum 4.

The root is √(x² − bx − c) with 4 − r² above, 126 is ``total``. ``check`` scans the equation."""
import math

PARAMS = {'b': 4, 'c': 1, 'total': 126}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'b': 6}, {'b': 3, 'c': 5}, {'b': 5, 'c': 2, 'total': 30}]


def solve(b, c, total):
    # 5t + 25/t = total
    d = math.sqrt(total * total - 500)
    roots = [t for t in ((total - d) / 10, (total + d) / 10) if t >= 1]          # t = 5ʳ, r ≥ 0
    out = 0
    for t in roots:
        r = math.log(t, 5)
        out += b if r > 1e-12 or b * b + 4 * c > 0 else b / 2
    return out


def check(b, c, total):
    def g(x):
        s = x * x - b * x - c
        if s < 0:
            return None
        r = math.sqrt(s)
        return 5 ** (1 + r) + 5 ** ((4 - s) / (2 + r)) - total
    n = 40000
    xs = [-10.00037 + 25 * k / n for k in range(n)]
    ends = [(b - math.sqrt(b * b + 4 * c)) / 2, (b + math.sqrt(b * b + 4 * c)) / 2]
    found = [e for e in ends if abs(5 + 25 - total) < 1e-9]                      # r = 0
    for p, q in zip(xs, xs[1:]):
        u, v = g(p), g(q)
        if u is not None and v is not None and u * v < 0:
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            found.append(p)
    return sum(found)
