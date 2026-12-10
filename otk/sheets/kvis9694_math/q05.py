"""ข้อ 1.5 — vertex (−1, 432): y = a(x + 1)² + 432, and a root k gives a(k + 1)² = −432, so a = −432/m² with m² | 432 = 2⁴3³:
m² ∈ {1, 4, 9, 16, 36, 144}, 6 integer values of a.

The answer is the count. ``solve`` counts the square divisors; ``check`` tries every integer a from −V to −1 against roots |k| ≤ V.
"""

PARAMS = {"V": 432}
ANSWER = 6
VARIANTS = [{"V": 36}, {"V": 100}, {"V": 7}]


def solve(V=432):
    return sum(1 for m in range(1, V + 1) if V % (m * m) == 0)


def check(V=432):
    return sum(1 for a in range(-V, 0) if any(a * (k + 1) ** 2 == -V for k in range(-V - 1, V + 1)))
