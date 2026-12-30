"""ข้อ 5 — g(x) = 3f(x), and f(x) = 1 only for x = 0³ + 1 = 1.

``check`` bisects f from its definition and scans for g(x) = v."""
PARAMS = {'v': 3}
ANSWER = '{1}'
VARIANTS = [{'v': 9}]


def solve(v=3):
    # f(t³ + 1) = t + 1 = v/3
    return f'{{{(v // 3 - 1) ** 3 + 1}}}'


def check(v=3):
    def f(x):
        lo, hi = -10.0, 10.0
        for _ in range(80):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if t ** 3 + 1 < x else (lo, t)
        return lo + 1
    found = [x for x in range(-30, 31) if abs(3 * f(x) - v) < 1e-4]
    return '{' + ', '.join(map(str, found)) + '}'
