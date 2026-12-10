"""ข้อ 2 — x r y ⇔ m | (x² − y²) (m = 3): reflexive, symmetric and transitive (x² ≡ y² mod m); not antisymmetric (1 r 2 and 2 r 1); the
classes follow the squares mod 3, {0, 1}: two classes. Option (4) is false.

``solve`` counts the squares mod m; ``check`` tests each property on −2m…3m and counts the classes by brute force. The answer is the
tuple of false options.
"""

PARAMS = {"m": 3}
ANSWER = (4,)
VARIANTS = [{"m": 5}, {"m": 4}, {"m": 2}]


def solve(m=3):
    classes = len({x * x % m for x in range(m)})
    return tuple(k for k, v in {1: True, 2: True, 3: True, 4: m == 1, 5: classes == 2}.items() if not v)


def check(m=3):
    zs = range(-2 * m, 3 * m + 1)

    def r(x, y):
        return (x * x - y * y) % m == 0

    reps = []
    for x in zs:
        if not any(r(x, c) for c in reps):
            reps.append(x)
    stmts = {
        1: all(r(x, x) for x in zs),
        2: all(r(y, x) for x in zs for y in zs if r(x, y)),
        3: all(r(x, z) for x in zs for y in zs for z in zs if r(x, y) and r(y, z)),
        4: all(x == y for x in zs for y in zs if r(x, y) and r(y, x)),
        5: len(reps) == 2,
    }
    return tuple(k for k, v in stmts.items() if not v)
