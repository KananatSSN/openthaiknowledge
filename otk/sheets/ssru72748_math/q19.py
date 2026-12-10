"""ข้อ 14.1 — φ(x) = kx³ mod 21 (k = 7) from Z: additive iff 21 | 3kxy(x + y) for all x, y (21 | 6k), multiplicative iff k² ≡ k; k = 7 meets
both (49 ≡ 7): a ring homomorphism.

The answer is the verdict. ``check`` tests both laws on −15…15.
"""

PARAMS = {"k": 7}
ANSWER = "ring homomorphism"
VARIANTS = [{"k": 14}, {"k": 0}, {"k": 3}]


def solve(k=7):
    return "ring homomorphism" if 6 * k % 21 == 0 and (k * k - k) % 21 == 0 else "not a ring homomorphism"


def check(k=7):
    xs = range(-15, 16)

    def phi(x):
        return k * x ** 3 % 21

    ok = all(phi(x + y) == (phi(x) + phi(y)) % 21 and phi(x * y) == phi(x) * phi(y) % 21 for x in xs for y in xs)
    return "ring homomorphism" if ok else "not a ring homomorphism"
