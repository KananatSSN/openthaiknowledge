"""ข้อ 29 — clearing b gives ab = 6 and b² = 2a − 2, so b³ + 2b − 12 = 0: b = 2, a = 3 and P(0) + Q(1) = 2 + 2 = 4.

The answer is P(0) + Q(1). ``check`` scans b numerically."""

PARAMS = {'k': 2, 'u': (2, 5)}
ANSWER = 4
VARIANTS = [{'u': (2, 4)}, {'k': 1, 'u': (1, 5)}, {'k': 3, 'u': (3, 6)}]
TOL = 1e-6
NOTE = 'Variants change the factor 2 or the points where Q is taken; each keeps one real solution.'


def solve(k=2, u=(2, 5)):
    import numpy as np
    # a + b = k(u1 + a)/b and 2a + b = k(u2 + a)/b  ->  ab = k(u2 - u1), b^2 = k u1 + k a - ab ... solve numerically on b
    m = k * (u[1] - u[0])                       # ab
    # b(a + b) = k(u1 + a) with a = m / b: m + b^2 = k u1 + k m / b  ->  b^3 + (m - k u1) b - k m = 0
    rs = [r.real for r in np.roots([1, 0, m - k * u[0], -k * m]) if abs(r.imag) < 1e-9 and abs(r.real) > 1e-9]
    out = {round(b + (1 + m / b) / b, 9) for b in rs}
    assert len(out) == 1
    v = out.pop()
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(k=2, u=(2, 5)):
    def h(b):
        # from P(2) = kQ(u2): a = (k u2 - b^2)/(2b - k); then test b·P(1) = k(u1 + a)
        a_ = (k * u[1] - b * b) / (2 * b - k)
        return b * (a_ + b) - k * (u[0] + a_), a_
    sols = set()
    xs = [-50 + i * 0.001 for i in range(100001)]
    for lo, hi in zip(xs, xs[1:]):
        if min(abs(lo), abs(hi), abs(2 * lo - k), abs(2 * hi - k)) < 1e-6 or (lo < 0 < hi) or (2 * lo < k < 2 * hi):
            continue
        if h(lo)[0] == 0 or h(lo)[0] * h(hi)[0] < 0:
            for _ in range(80):
                m = (lo + hi) / 2
                if h(lo)[0] * h(m)[0] <= 0:
                    hi = m
                else:
                    lo = m
            r, a_ = h(lo)
            if abs(r) < 1e-6:
                sols.add(round(lo + (1 + a_) / lo, 6))
    assert len(sols) == 1
    v = sols.pop()
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
