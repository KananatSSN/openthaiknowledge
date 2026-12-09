"""ข้อ 17.1 — 7 is not prime in Z[√−5]: 3² + 5 = 14, so 7 | (3 + √−5)(3 − √−5), but 7 divides neither factor.

A "show that" item; the answer records the verdict. ``solve`` looks for x with x² ≡ −5 (mod q) (then q | (x + √−5)(x − √−5) and
q ∤ x ± √−5); ``check`` searches pairs in a box with q | yz, q ∤ y, q ∤ z.
"""

from ._quad import box, divides, mul

PARAMS = {"q": 7, "d": 5}
ANSWER = "not prime"
VARIANTS = [{"q": 11}, {"q": 3}, {"q": 13}]
NOTE = "A 'show that' item; recorded as the verdict."


def solve(q=7, d=5):
    return "not prime" if any((x * x + d) % q == 0 for x in range(q)) else "prime"


def check(q=7, d=5):
    qq = (q, 0)
    els = box(6)
    bad = any(divides(qq, mul(y, z, d), d) and not divides(qq, y, d) and not divides(qq, z, d) for y in els for z in els)
    return "not prime" if bad else "prime"
