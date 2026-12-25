"""ข้อ 4 — if aˣ = x then a^(aˣ) = aˣ = x; as aˣ rises, aˣ > x would give a^(aˣ) > aˣ > x, so the other way holds too. Both are true.

``a`` is an example above 1. The answer is ((1), (2)). ``check`` finds the roots of both equations."""
import math

PARAMS = {'a': 1.3}
ANSWER = (True, True)
VARIANTS = [{'a': 0.01}, {'a': 0.5}, {'a': 2}]


def solve(a):
    return True, a >= math.exp(-math.e)                   # below e^(−e) two numbers can swap places


def check(a):
    def roots(g):
        xs = [-3.00371 + k / 1000 for k in range(12000)]
        out = []
        for p, q in zip(xs, xs[1:]):
            if g(p) * g(q) < 0:
                for _ in range(60):
                    m = (p + q) / 2
                    p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
                out.append(p)
        return out
    power = lambda x: a ** min(x, 700)
    one, two = lambda x: power(x) - x, lambda x: power(power(x)) - x
    return all(abs(two(x)) < 1e-9 for x in roots(one)), all(abs(one(x)) < 1e-9 for x in roots(two))
