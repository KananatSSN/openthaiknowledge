"""ข้อ 2.1 — φ(x) = (x² + x mod 2, x^p + x mod p) (p = 3): x² + x is even and x^p ≡ x (Fermat), so φ(x) = (0, 2x mod p) — a homomorphism with
kernel pZ and image {0} × Z_p; hence Z/3Z ≅ {0} × Z₃.

The answer is (verdict, d with Ker φ = dZ, |image|). ``solve`` uses Fermat's little theorem; ``check`` evaluates φ on a range.
"""

from math import gcd

PARAMS = {"p": 3}
ANSWER = ("homomorphism", 3, 3)
VARIANTS = [{"p": 5}, {"p": 7}, {"p": 2}]
NOTE = "The proof part (first isomorphism theorem) is recorded through the kernel and the image."


def solve(p=3):
    q = p // gcd(2, p)                                    # 2x mod p vanishes iff q | x
    return ("homomorphism", q, q)


def check(p=3):
    xs = range(-30, 31)

    def phi(x):
        return ((x * x + x) % 2, (x ** p + x) % p)

    hom = all(phi(x + y) == ((phi(x)[0] + phi(y)[0]) % 2, (phi(x)[1] + phi(y)[1]) % p) for x in xs for y in xs)
    g = 0
    for x in xs:
        if phi(x) == (0, 0):
            g = gcd(g, x)
    return ("homomorphism" if hom else "not a homomorphism", g, len({phi(x) for x in xs}))
