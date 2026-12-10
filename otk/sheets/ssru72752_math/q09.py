"""ข้อ 5.1 — φ(a) = diag(ka, a) in M₂(Z₆) (k = 3): additive, and φ(ab) = φ(a)φ(b) needs k² ≡ k mod 6; 9 ≡ 3, so a ring homomorphism.

The answer is the verdict. ``check`` tests both laws on −12…12.
"""

PARAMS = {"k": 3}
ANSWER = "ring homomorphism"
VARIANTS = [{"k": 2}, {"k": 4}, {"k": 5}]


def solve(k=3):
    return "ring homomorphism" if (k * k - k) % 6 == 0 else "not a ring homomorphism"


def check(k=3):
    def phi(a):
        return (k * a % 6, a % 6)                         # the diagonal

    xs = range(-12, 13)
    ok = all(phi(a + b) == ((phi(a)[0] + phi(b)[0]) % 6, (phi(a)[1] + phi(b)[1]) % 6)
             and phi(a * b) == (phi(a)[0] * phi(b)[0] % 6, phi(a)[1] * phi(b)[1] % 6) for a in xs for b in xs)
    return "ring homomorphism" if ok else "not a ring homomorphism"
