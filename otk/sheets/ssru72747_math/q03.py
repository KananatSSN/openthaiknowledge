"""ข้อ 3 — in a group: (1) a² = b² ⇒ a = b fails (a = (1 2), b = e); (2) cancellation, (3) ∘(a) = 1 ⇒ a = e, (4) (abc)⁻¹ = c⁻¹b⁻¹a⁻¹ and
(5) a ≠ e, a^P = e (P = 5 prime) ⇒ ∘(a) = P all hold.

``solve`` reasons as above (5 holds iff P is prime); ``check`` tests each statement on every element of S₃, Z₅ and Z₄ (as
permutation groups). The answer is the tuple of false options.
"""

from otk.sheets.ssru72745_math._grp import closure, compose, cycle, inverse, symmetric

PARAMS = {"P": 5}
ANSWER = (1,)
VARIANTS = [{"P": 4}, {"P": 3}, {"P": 6}]


def solve(P=5):
    prime = P > 1 and all(P % q for q in range(2, P))
    return tuple(k for k, v in {1: False, 2: True, 3: True, 4: True, 5: prime}.items() if not v)


def check(P=5):
    groups = [(3, symmetric(3)), (5, sorted(closure([cycle(5, 1, 2, 3, 4, 5)], 5))), (4, sorted(closure([cycle(4, 1, 2, 3, 4)], 4))),
              (6, sorted(closure([cycle(6, 1, 2, 3, 4, 5, 6)], 6)))]
    stmts = {k: True for k in range(1, 6)}
    for n, G in groups:
        e = tuple(range(n))

        def pw(a, k, e=e):
            out = e
            for _ in range(k):
                out = compose(out, a)
            return out

        def order(a, e=e):
            k, x = 1, a
            while x != e:
                x, k = compose(x, a), k + 1
            return k

        for a in G:
            if order(a) == 1 and a != e:
                stmts[3] = False
            if a != e and pw(a, P) == e and order(a) != P:
                stmts[5] = False
            for b in G:
                if pw(a, 2) == pw(b, 2) and a != b:
                    stmts[1] = False
                for c in G:
                    if compose(a, b) == compose(a, c) and b != c:
                        stmts[2] = False
                    if inverse(compose(compose(a, b), c)) != compose(compose(inverse(c), inverse(b)), inverse(a)):
                        stmts[4] = False
    return tuple(k for k, v in stmts.items() if not v)
