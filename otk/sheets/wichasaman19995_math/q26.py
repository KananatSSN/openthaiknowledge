"""ข้อ 26 — 1 ± 2i give the factor x² − 2x + 5, so P = (x² − 2x + 5)(x² + px − 1); a rational root of
x² + px − 1 is ±1, forcing p = 0, and P(2) = 5 · 3 = 15.

The answer is P(x0) for P = x⁴ + ax³ + bx² + cx + const (None unless one value fits). ``check`` searches
integer a, b, c directly."""


PARAMS = {'re': 1, 'im': 2, 'const': -5, 'x0': 2}
ANSWER = 15
VARIANTS = [{'x0': 3}, {'x0': -1}, {'re': 2, 'im': 1}]


def solve(re=1, im=2, const=-5, x0=2):
    n = re * re + im * im
    if const % n:
        return None
    q = const // n                                # the other factor is x² + px + q
    values = set()
    for r in [d for d in range(1, abs(q) + 1) if q % d == 0]:
        for root in (r, -r):
            p = -(root + q // root)
            values.add((x0 * x0 - 2 * re * x0 + n) * (x0 * x0 + p * x0 + q))
    return values.pop() if len(values) == 1 else None


def check(re=1, im=2, const=-5, x0=2):
    z = complex(re, im)
    divisors = [d for d in range(1, abs(const) + 1) if const % d == 0]
    values = set()
    for a in range(-20, 21):
        for b in range(-30, 31):
            for c in range(-40, 41):
                P = lambda x: x ** 4 + a * x ** 3 + b * x ** 2 + c * x + const
                if abs(P(z)) < 1e-9 and any(P(s * d) == 0 for d in divisors for s in (1, -1)):
                    values.add(P(x0))
    return values.pop() if len(values) == 1 else None
