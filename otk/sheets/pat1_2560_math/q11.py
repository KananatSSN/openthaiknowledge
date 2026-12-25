"""ข้อ 11 — the ratio is −log x: S converges only for 1/10 < x < 10, so ก fails (x = 0.01); log 100 = 2 diverges;
at x = 1/10 every term is −1, giving −100. ข and ค hold.

ก covers lo < x < hi; ข uses x = far; ค uses x = 10ᵉ, ``count`` terms and the sum ``claim``. ``check`` works with the
terms."""
import math

PARAMS = {'lo': 0, 'hi': 10, 'far': 100, 'e': -1, 'count': 100, 'claim': -100}
ANSWER = 'ขค'
VARIANTS = [{'lo': 0.1}, {'far': 5}, {'claim': 100}, {'e': 1, 'count': 50, 'claim': 0, 'hi': 8, 'lo': 1}]


def solve(lo, hi, far, e, count, claim):
    a = lo >= 0.1 and hi <= 10
    b = not 0.1 < far < 10
    total = count * e if e == -1 else -sum((-e) ** n for n in range(1, count + 1))
    return ''.join(n for n, t in zip('กขค', (a, b, total == claim)) if t) or 'ไม่มี'


def check(lo, hi, far, e, count, claim):
    dies = lambda x: abs(math.log10(x)) < 1 + 1e-12 and abs(math.log10(x)) ** 10 ** 7 < 1e-3
    a = all(dies(lo + (hi - lo) * k / 1000) for k in range(1, 1000))
    total = 0
    sign = 1
    power = 1
    for _ in range(count):
        power *= e
        total += sign * power
        sign = -sign
    return ''.join(n for n, t in zip('กขค', (a, not dies(far), total == claim)) if t) or 'ไม่มี'
