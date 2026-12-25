"""ข้อ 23 — the exponents ½ + ¼ + ⅛ + … add to 1, so log_a 2 = ⅓ and a = 8. With u = 2^(log b): u² − 2u = 8, u = 4, b = 100.
a + b = 108, not 102; a log b = 16: only ข.

⅓ is ``s``, 8 is ``k`` and ``claims`` are 102 and 16. ``check`` finds a and b by bisection on the printed equations."""
import math
from fractions import Fraction

PARAMS = {'s': Fraction(1, 3), 'k': 8, 'claims': (102, 16)}
ANSWER = 'ข'
VARIANTS = [{'claims': (108, 16)}, {'s': Fraction(1, 2), 'claims': (102, 8)}, {'k': 48, 'claims': (1008, 16)}]


def solve(s, k, claims):
    a = 2 ** float(1 / s)
    e = math.log2(1 + math.sqrt(1 + k))
    facts = (a + 10 ** e, a * e)
    return ''.join(n for n, f, c in zip('กข', facts, claims) if math.isclose(f, c)) or 'ไม่มี'


def check(s, k, claims):
    def root(g, lo, hi):
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) < 0 else (lo, m)
        return lo
    a = root(lambda a: float(s) - sum(math.log(2) / 2 ** j for j in range(1, 60)) / math.log(a), 1.01, 1e4)
    b = root(lambda b: 4 ** math.log10(b) - 2 * b ** math.log10(2) - k, 1.0, 1e6)
    facts = (a + b, a * math.log10(b))
    return ''.join(n for n, f, c in zip('กข', facts, claims) if math.isclose(f, c, rel_tol=1e-7)) or 'ไม่มี'
