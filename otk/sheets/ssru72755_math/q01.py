"""ข้อ 1.1 — φ a homomorphism, ∘(a) = n (n = 6): φ(a)ⁿ = e, so ∘(φ(a)) divides n: 1, 2, 3 or 6 (each occurs).

The answer is the possible orders. ``solve`` lists the divisors of n; ``check`` collects ∘(φ(1)) over every homomorphism Z_n → Z_m,
m ≤ 2n.
"""

PARAMS = {"n": 6}
ANSWER = (1, 2, 3, 6)
VARIANTS = [{"n": 4}, {"n": 7}, {"n": 12}]


def solve(n=6):
    return tuple(d for d in range(1, n + 1) if n % d == 0)


def check(n=6):
    found = set()
    for m in range(1, 2 * n + 1):
        for k in range(m):
            if n * k % m == 0:                              # x ↦ kx is well defined on Z_n
                o, s = 1, k % m
                while s:
                    s, o = (s + k) % m, o + 1
                found.add(o)
    return tuple(sorted(found))
