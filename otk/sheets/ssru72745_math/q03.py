"""ข้อ 3 — which statements hold in every group G? (1) ∘(a) = 3 ⇒ a^E = a (E = 10 ≡ 1 mod 3): true; (2) ab = e ⇒ b = a⁻¹: true
(multiply by a⁻¹ on the left); (3) (ab)² = a²b², (4) (ab)⁻¹ = a⁻¹b⁻¹, (5) ∘(ab) = lcm(∘(a), ∘(b)) fail in S₃.

``solve`` reasons as above; ``check`` tests each statement on every element of S₃ and Z₃ (as permutation groups). The answer is
the tuple of true options.
"""

from ._grp import closure, compose, cycle, inverse, symmetric

PARAMS = {"E": 10}
ANSWER = (1, 2)
VARIANTS = [{"E": 7}, {"E": 11}, {"E": 3}]
NOTE = ("The printed key marks only (ก), arguing that in (ข) b need not be a's inverse unless also ba = e; but in a group ab = e "
        "already gives b = a⁻¹(ab) = a⁻¹. Recorded as both (ก) and (ข).")


def solve(E=10):
    return tuple(k for k, v in {1: E % 3 == 1, 2: True, 3: False, 4: False, 5: False}.items() if v)


def check(E=10):
    groups = [symmetric(3), sorted(closure([cycle(3, 1, 2, 3)], 3))]
    e = tuple(range(3))

    def pw(a, k):
        out = e
        for _ in range(k):
            out = compose(out, a)
        return out

    def order(a):
        k, x = 1, a
        while x != e:
            x, k = compose(x, a), k + 1
        return k

    def lcm(a, b):
        from math import gcd
        return a * b // gcd(a, b)

    stmts = {k: True for k in range(1, 6)}
    for G in groups:
        for a in G:
            if order(a) == 3 and pw(a, E) != a:
                stmts[1] = False
            for b in G:
                ab = compose(a, b)
                if ab == e and b != inverse(a):
                    stmts[2] = False
                if compose(ab, ab) != compose(pw(a, 2), pw(b, 2)):
                    stmts[3] = False
                if inverse(ab) != compose(inverse(a), inverse(b)):
                    stmts[4] = False
                if order(ab) != lcm(order(a), order(b)):
                    stmts[5] = False
    return tuple(k for k, v in stmts.items() if v)
