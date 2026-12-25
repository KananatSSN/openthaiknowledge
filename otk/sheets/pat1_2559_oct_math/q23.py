"""ข้อ 23 — σ = 5 and σ/μ = 0.625 give μ = 8. The mean of the squares is 25 + 64 = 89 (ก); −xᵢ has the same spread (ข);
Σ(xᵢ − c)² is least at c = 8, not 5 (ค is wrong).

``claims`` are the 89, 5 and 5 stated. ``check`` tests data with that mean and variance."""
import math
from fractions import Fraction

PARAMS = {'cv': Fraction(5, 8), 'var': 25, 'claims': (89, 5, 5)}
ANSWER = 'กข'
VARIANTS = [{'cv': 1}, {'claims': (89, -5, 8)}, {'var': 36, 'cv': Fraction(3, 4)}]


def solve(cv, var, claims):
    s = math.isqrt(var)
    mu = s / cv
    facts = (var + mu * mu, s, mu)
    return ''.join(n for n, f, c in zip('กขค', facts, claims) if f == c) or 'ไม่มี'


def check(cv, var, claims):
    s = Fraction(math.isqrt(var))
    mu = s / cv
    out = []
    for data in ([mu - s] * 5 + [mu + s] * 5, [mu - 2 * s, mu + 2 * s] + [mu - s / 2] * 4 + [mu + s / 2] * 4):
        mean = lambda v: sum(v) / Fraction(len(v))
        sd = lambda v: math.sqrt(mean([(x - mean(v)) ** 2 for x in v]))
        if abs(sd(data) - s) > 1e-9:
            continue
        total = lambda c: sum((x - c) ** 2 for x in data)
        h = Fraction(1, 100)
        out.append((mean([x * x for x in data]) == claims[0], abs(sd([-x for x in data]) - claims[1]) < 1e-9,
                    total(claims[2]) < min(total(claims[2] - h), total(claims[2] + h))))
    assert out and len(set(out)) == 1
    return ''.join(n for n, t in zip('กขค', out[0]) if t) or 'ไม่มี'
