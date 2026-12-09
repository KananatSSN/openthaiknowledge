"""ข้อ 2 — x r y ⇔ 2 | (x² + y²) ⇔ x, y have the same parity: an equivalence relation; the class of 0 is all even numbers, not
{0, ±4, ±16, …}: option (5) is false.

``solve`` uses parity; ``check`` tests each property on −12…12 and compares the class of 0 with the printed set (even squares). The
answer is the tuple of false options. (m is the divisor, 2 as printed; for m = 3 or 5 the relation is not transitive.)
"""

PARAMS = {"m": 2}
ANSWER = (5,)
VARIANTS = [{"m": 3}, {"m": 5}, {"m": 4}]


def solve(m=2):
    if m == 2:
        return (5,)
    zs = range(-12, 13)

    def r(x, y):
        return (x * x + y * y) % m == 0

    refl = all(r(x, x) for x in zs)
    trans = all(r(x, z) for x in zs for y in zs for z in zs if r(x, y) and r(y, z))
    return tuple(k for k, v in {1: refl, 2: True, 3: trans, 4: refl and trans, 5: False}.items() if not v)


def check(m=2):
    zs = range(-12, 13)

    def r(x, y):
        return (x * x + y * y) % m == 0

    refl = all(r(x, x) for x in zs)
    sym = all(r(y, x) for x in zs for y in zs if r(x, y))
    trans = all(r(x, z) for x in zs for y in zs for z in zs if r(x, y) and r(y, z))
    cls0 = {x for x in zs if r(0, x)}
    printed = {x for x in zs if x % 2 == 0 and round(abs(x) ** 0.5) ** 2 == abs(x)}
    return tuple(k for k, v in {1: refl, 2: sym, 3: trans, 4: refl and sym and trans, 5: cls0 == printed}.items() if not v)
