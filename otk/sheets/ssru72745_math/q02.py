"""ข้อ 2 — x r y ⇔ m | (x + (m − 1)y) on Z (m = 3: 3 | (x + 2y)): x + (m − 1)y ≡ x − y, so r is congruence mod m — reflexive, symmetric,
transitive, x r y ⇒ x² r y², with m classes. Option (5) "two classes" is false (it is true only for m = 2).

``solve`` reasons from the congruence; ``check`` tests each property on −2m…3m and counts the classes by brute force. The answer is
the tuple of false options.
"""

PARAMS = {"m": 3}
ANSWER = (5,)
VARIANTS = [{"m": 2}, {"m": 4}, {"m": 5}]


def solve(m=3):
    return tuple(k for k, v in {1: True, 2: True, 3: True, 4: True, 5: m == 2}.items() if not v)


def check(m=3):
    zs = range(-2 * m, 3 * m + 1)

    def r(x, y):
        return (x + (m - 1) * y) % m == 0

    classes = []
    for x in zs:
        if not any(r(x, c) for c in classes):
            classes.append(x)
    stmts = {
        1: all(r(x, x) for x in zs),
        2: all(r(y, x) for x in zs for y in zs if r(x, y)),
        3: all(r(x, z) for x in zs for y in zs for z in zs if r(x, y) and r(y, z)),
        4: all(r(x * x, y * y) for x in zs for y in zs if r(x, y)),
        5: len(classes) == 2,
    }
    return tuple(k for k, v in stmts.items() if not v)
