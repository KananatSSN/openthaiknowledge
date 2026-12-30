"""ข้อ 17 — f has the roots −1, −2, −4, −8; f(x²) and f(x⁴) have none and f(x³) gives −1, −∛2, −∛4, −2: T has 6 elements and 64 subsets.

``check`` finds the zeros of each factor by sign changes; third = False leaves out f(x³)."""
PARAMS = {'third': True}
ANSWER = 64
VARIANTS = [{'third': False}]


def solve(third=True):
    roots = {-1.0, -2.0, -4.0, -8.0}
    if third:
        roots |= {-round(v ** (1 / 3), 9) for v in (1, 2, 4, 8)}
    return 2 ** len(roots)


def check(third=True):
    def f(x):
        return x ** 4 + 15 * x ** 3 + 70 * x * x + 120 * x + 64
    found = set()
    for n in (1, 2, 3, 4) if third else (1, 2, 4):
        xs = [k / 50 + 0.0007 for k in range(-600, 601)]
        v = [f(x ** n) for x in xs]
        for a, b, u, w in zip(xs, xs[1:], v, v[1:]):
            if u * w < 0:
                for _ in range(60):
                    x = (a + b) / 2
                    a, b = (a, x) if (f(x ** n) > 0) == (w > 0) else (x, b)
                found.add(round(a, 5))
    return 2 ** len(found)
