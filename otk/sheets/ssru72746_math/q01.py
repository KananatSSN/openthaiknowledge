"""ข้อ 1 — φ : Z → Z₃, φ(x) = kx mod 3 (k = 2): a homomorphism with φ(3x) = 0, φ(2x) = 4x = x, onto Z₃, but Ker φ = 3Z ≠ {0}:
option (4) is false.

``solve`` reasons mod 3; ``check`` tests each statement on −30…30. The answer is the tuple of false options.
"""

PARAMS = {"k": 2}
ANSWER = (4,)
VARIANTS = [{"k": 1}, {"k": 0}, {"k": 4}]


def solve(k=2):
    stmts = {1: True, 2: True, 3: (2 * k) % 3 == 1, 4: False, 5: k % 3 != 0}
    return tuple(i for i, v in stmts.items() if not v)


def check(k=2):
    xs = range(-30, 31)

    def phi(x):
        return k * x % 3

    stmts = {
        1: all(phi(x + y) == (phi(x) + phi(y)) % 3 for x in xs for y in xs),
        2: all(phi(3 * x) == 0 for x in xs),
        3: all(phi(2 * x) == x % 3 for x in xs),
        4: [x for x in xs if phi(x) == 0] == [0],
        5: {phi(x) for x in xs} == {0, 1, 2},
    }
    return tuple(i for i, v in stmts.items() if not v)
