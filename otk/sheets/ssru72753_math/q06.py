"""ข้อ 1.6 — ⟨7⟩ in Z₁₁*: 7 has order 10 (7² = 5, 7⁵ = 10 = −1), so |⟨7⟩| = 10.

The answer is the size. ``solve`` uses the order's divisors of p − 1; ``check`` lists the powers.
"""

PARAMS = {"g": 7, "p": 11}
ANSWER = 10
VARIANTS = [{"g": 3}, {"g": 10}, {"g": 2, "p": 7}]


def solve(g=7, p=11):
    return min(d for d in range(1, p) if (p - 1) % d == 0 and pow(g, d, p) == 1)


def check(g=7, p=11):
    S, x = set(), 1
    while x not in S:
        S.add(x)
        x = x * g % p
    return len(S)
