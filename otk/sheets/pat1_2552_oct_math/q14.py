"""ข้อ 14 — aₙ = 1 converges but its series does not; the terms 1 + aₙ/2ⁿ tend to 1, so that series never converges. Both are wrong.

``given`` is the condition in ก ('sequence': aₙ converges, 'absolute': Σ|aₙ| converges) and ``c`` the 1 in ข. The answer is (ก, ข). ``check``
tries sample sequences and looks at the sum of the terms N to 2N."""
import math

PARAMS = {'given': 'sequence', 'c': 1}
ANSWER = (False, False)
VARIANTS = [{'c': 0}, {'given': 'absolute'}, {'given': 'absolute', 'c': 0}]


def solve(given, c):
    return given == 'absolute', c == 0


def check(given, c):
    N = 1000
    small = lambda f: abs(math.fsum(f(n) for n in range(N, 2 * N))) < 0.01
    samples = (lambda n: 1, lambda n: 1 / n, lambda n: (-1) ** n / n, lambda n: 1 / n ** 2, lambda n: 0.5 ** n)
    if given == 'absolute':
        ok = [a for a in samples if small(lambda n: abs(a(n)))]
    else:
        ok = [a for a in samples if abs(a(N) - a(2 * N)) < 0.01]
    second = all(small(lambda n: c + a(n) * 0.5 ** n) for a in samples if small(a))
    return all(map(small, ok)), second
