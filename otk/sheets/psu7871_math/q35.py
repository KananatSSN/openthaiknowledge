"""ข้อ 35 — a rational root above 1 is p/q with p | 2, q | 100: only 2. Then 2n = Σₖ₌₂¹⁰⁰ k·2ᵏ + 2 = 99·2¹⁰¹ + 2, so
n = 99·2¹⁰⁰ + 1.

The answer is n. ``N`` is the top degree. ``solve`` uses Σk2ᵏ = (N − 1)2^(N+1) + 2; ``check`` tries every rational-root candidate."""

from fractions import Fraction

PARAMS = {'N': 100}
ANSWER = 99 * 2 ** 100 + 1
VARIANTS = [{'N': 10}, {'N': 20}, {'N': 50}]


def solve(N=100):
    return ((N - 1) * 2 ** (N + 1) + 2 - 2 + 2) // 2


def check(N=100):
    out = set()
    for p in (1, 2):
        for q in range(1, N + 1):
            if N % q == 0 and Fraction(p, q) > 1:
                r = Fraction(p, q)
                n = (sum(k * r ** k for k in range(2, N + 1)) + 2) / r
                if n.denominator == 1:
                    out.add(int(n))
    return out.pop() if len(out) == 1 else None
