"""ข้อ 11.1 — φ(x) = kx² mod 10 (k = 5) on (Z, +): φ(x + y) − φ(x) − φ(y) = 2kxy, which is 0 mod 10 for all x, y iff 5 | k; so φ is a
homomorphism (5x² ≡ 5x mod 10).

The answer is the verdict. ``check`` tests additivity on −20…20.
"""

PARAMS = {"k": 5}
ANSWER = "homomorphism"
VARIANTS = [{"k": 2}, {"k": 0}, {"k": 4}]


def solve(k=5):
    return "homomorphism" if 2 * k % 10 == 0 else "not a homomorphism"


def check(k=5):
    xs = range(-20, 21)
    ok = all(k * (x + y) ** 2 % 10 == (k * x * x + k * y * y) % 10 for x in xs for y in xs)
    return "homomorphism" if ok else "not a homomorphism"
