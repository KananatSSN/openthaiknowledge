"""ข้อ 9 — 1 → 4 → −5 → −11, and g(t) = t − (1 − t)² gives g(5) = −11. The answer is the argument of g.

``check`` looks for the option with the same value; x is the starting number."""
PARAMS = {'x': 1}
ANSWER = 5
VARIANTS = [{'x': 1.5}]


def solve(x=1):
    v = x
    for _ in range(3):
        v = v - 6 if v < -2 else 3 * v + 1 if v < 2 else 3 - 2 * v
    # t − (1 − t)² = v with the larger root
    return next((t for t in (5, 4, 3, 2, 1) if -t * t + 3 * t - 1 == v), 'ไม่มี')


def check(x=1):
    def f(v):
        if v < -2:
            return v - 6
        return 3 * v + 1 if v < 2 else 3 - 2 * v

    def g(t):
        u = 1 - t
        return 1 - u - u * u
    good = [t for t in (5, 4, 3, 2, 1) if g(t) == f(f(f(x)))]
    return good[0] if good else 'ไม่มี'
