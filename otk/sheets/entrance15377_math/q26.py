"""ข้อ 26 — f′ = x(x + 4)(x − 1): f falls to −4, rises to 0, falls to 1; so it does not rise all the way over (−4, 1).

``check`` compares values of f along each interval."""
PARAMS = {'rise': (-4, 1)}
ANSWER = '3'
VARIANTS = [{'rise': (-4, 0)}]


def solve(rise=(-4, 1)):
    ok = (rise[0] >= -4 and rise[1] <= 0) or rise[0] >= 1
    true = (True, True, ok, True)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t) or 'ไม่มี'


def check(rise=(-4, 1)):
    def f(x):
        return x ** 4 / 4 + x ** 3 - 2 * x * x - 12

    def steps(lo, hi, n=600):
        v = [f(lo + (hi - lo) * i / n) for i in range(n + 1)]
        return [q - p for p, q in zip(v, v[1:])]
    true = (abs(f(1e-5) - f(-1e-5)) / 2e-5 < 1e-6, f(0) == -12 and f(0) > max(f(0.01), f(-0.01)),
            min(steps(*rise)) > 0, max(steps(-40, -4)) < 0)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t) or 'ไม่มี'
