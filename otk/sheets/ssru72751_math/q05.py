"""ข้อ 2.3 — a ∗ k = ak² ≡ a for all a iff k² ≡ 1: k = 1 or 4; neither is an identity, since k ∗ a = ka² ≠ a (1 ∗ 2 = 4, 4 ∗ 2 = 1).

The answer is (the right identities, whether one is a two-sided identity). ``solve`` takes the square roots of 1 mod p; ``check``
searches the table.
"""

PARAMS = {"p": 5}
ANSWER = ((1, 4), False)
VARIANTS = [{"p": 7}, {"p": 3}, {"p": 13}]


def solve(p=5):
    ks = tuple(k for k in range(1, p) if k * k % p == 1)
    # k ∗ a = ka² = a for all a needs ka ≡ 1 for all a, impossible once p > 2
    return (ks, p == 2)


def check(p=5):
    G = range(1, p)

    def op(a, b):
        return a * b * b % p

    ks = tuple(k for k in G if all(op(a, k) == a for a in G))
    return (ks, any(all(op(k, a) == a for a in G) for k in ks))
