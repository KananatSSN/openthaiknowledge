"""ข้อ 25 — r > 1, so the first two series diverge; Σ1/rⁿ⁺¹ = 1/(r − 1) and Σ(−1)ⁿ/rⁿ⁺¹ = 1/(r + 1).

``r`` is the ratio. The answer lists the series with sum 1/(1 + r). ``check`` adds many terms."""
from math import pi, sin

PARAMS = {'r': 1 + sin(pi / 8)}
ANSWER = '4'
VARIANTS = [{'r': 0.5}]


def solve(r=PARAMS['r']):
    sums = []                           # (first term, ratio) of each series
    for first, q in ((1, r), (1, -r), (1 / r, 1 / r), (1 / r, -1 / r)):
        sums.append(first / (1 - q) if abs(q) < 1 else None)
    return ', '.join(str(i) for i, s in enumerate(sums, 1) if s is not None and abs(s - 1 / (1 + r)) < 1e-12)


def check(r=PARAMS['r']):
    terms = (lambda n: r ** n, lambda n: (-1) ** n * r ** n, lambda n: r ** (-n - 1), lambda n: (-1) ** n * r ** (-n - 1))
    return ', '.join(str(i) for i, t in enumerate(terms, 1)
                     if abs(sum(t(n) for n in range(300)) - 1 / (1 + r)) < 1e-9)
