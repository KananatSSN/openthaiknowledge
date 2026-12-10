"""ข้อ 4.2 — φ(x) = (kx)⁴ mod 6 (k = 3): 81x⁴ ≡ 3x⁴ ≡ 3x (mod 6) (x⁴ ≡ x mod 2), and x ↦ 3x is a ring homomorphism Z → Z₆ (9 ≡ 3).

The answer is the verdict. ``solve`` tests the laws on the residues 0…5 (φ depends only on x mod 6); ``check`` tests them on −30…30.
"""

PARAMS = {"k": 3}
ANSWER = "ring homomorphism"
VARIANTS = [{"k": 1}, {"k": 2}, {"k": 0}]


def _phi(k, x):
    return (k * x) ** 4 % 6


def _test(k, xs, red):
    return all(_phi(k, red(a + b)) == (_phi(k, a) + _phi(k, b)) % 6 and _phi(k, red(a * b)) == _phi(k, a) * _phi(k, b) % 6
               for a in xs for b in xs)


def solve(k=3):
    ok = _test(k, range(6), lambda v: v % 6)
    return "ring homomorphism" if ok else "not a ring homomorphism"


def check(k=3):
    ok = _test(k, range(-30, 31), lambda v: v)
    return "ring homomorphism" if ok else "not a ring homomorphism"
