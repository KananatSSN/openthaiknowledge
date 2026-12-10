"""ข้อ 1.11 — 1) is the definition; 2) has the wrong result (aᵐ ÷ aⁿ = aᵐ⁻ⁿ); 3) 64 ÷ 16000 = 0.004 holds: 2 true (option 2).

The answer is the number of true statements. ``check`` tests the rules on numbers."""

from fractions import Fraction

PARAMS = {'x': (8000, 2, 6, 16000)}
ANSWER = 2
VARIANTS = [{'x': (4000, 2, 6, 16000)}, {'x': (8000, 2, 6, 32000)}, {'x': (8000, 3, 9, 16000)}]


def solve(x=(8000, 2, 6, 16000)):
    a, p, e, d = x
    v = Fraction(a ** p, 10 ** e) / d
    sts = [True, False, v == Fraction(4, 1000)]
    return sum(sts)


def check(x=(8000, 2, 6, 16000)):
    a, p, e, d = x
    sts = [all(2 ** m == eval_pow for m, eval_pow in [(k, 2 ** k) for k in range(1, 6)]),
           all(abs(3.0 ** m / 3.0 ** n - 1 / 3.0 ** (m - n)) < 1e-12 for m in range(2, 6) for n in range(1, m)),
           abs(a ** p * 10.0 ** -e / d - 0.004) < 1e-12]
    return sum(sts)
