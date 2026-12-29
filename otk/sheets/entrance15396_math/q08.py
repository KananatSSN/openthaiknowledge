"""ข้อ 8 — Odd roots always exist; 1¹ = 1·1 too, 0ⁿ/0ⁿ has no value, and aˣ is never 0.

``check`` tests each statement on numbers."""
PARAMS = {'nonzero': False}                     # x ≠ 0 in statement 3
ANSWER = '1'
VARIANTS = [{'nonzero': True}]


def solve(nonzero=False):
    return '1, 3' if nonzero else '1'


def check(nonzero=False):
    V = [k / 2 for k in range(-8, 9)]

    def root(x, n):
        lo, hi = -100.0, 100.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m ** n < x else (lo, m)
        return lo
    one = all(abs(root(x, n) ** n - x) < 1e-9 for x in V for n in (1, 3, 5))
    two = [x for x in V if x > 0 and x ** x == x * x] == [2]
    three = all(x ** n != 0 and x ** n / x ** n == 1 for x in V for n in range(1, 6) if x or not nonzero)
    four = all(any(a ** x <= 0 for x in V) for a in (0.5, 2, 3))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
