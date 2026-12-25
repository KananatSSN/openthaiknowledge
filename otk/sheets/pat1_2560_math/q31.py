"""ข้อ 31 — with u = ln x: u(ln 2 + ln 3) ≥ u², so 0 ≤ u ≤ ln 6 and A = [1, 6]; a + b = 7.

The bases are p and q and the cap is 9. ``check`` scans the printed inequality on (0, cap]."""
import math

PARAMS = {'p': 2, 'q': 3, 'cap': 9}
ANSWER = 7
TOL = 1e-6
VARIANTS = [{'cap': 5}, {'p': 3, 'q': 4, 'cap': 20}, {'q': 5, 'cap': 12}]


def solve(p, q, cap):
    return 1 + min(p * q, cap)


def check(p, q, cap):
    good = lambda x: math.log(x, p) + math.log(x, q) >= math.log(x, p) * math.log(x, q)
    xs = [cap * k / 5000 for k in range(1, 5001)]
    inside = [good(x) for x in xs]
    first = inside.index(True)
    last = len(xs) - 1 - inside[::-1].index(True)
    assert all(inside[first:last + 1])

    def edge(bad, ok):
        for _ in range(60):
            m = (bad + ok) / 2
            bad, ok = (bad, m) if good(m) else (m, ok)
        return ok
    top = xs[last] if last == len(xs) - 1 else edge(xs[last + 1], xs[last])
    return edge(xs[first - 1], xs[first]) + top
