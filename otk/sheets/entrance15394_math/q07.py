"""ข้อ 7 — 2ᵏ·2⁻ᵏ = 1 with −k a whole number too, so every member has an inverse.

``check`` works with the exponents."""
PARAMS = {'natural': False}                     # k any whole number, or k ≥ 0
ANSWER = '3'
VARIANTS = [{'natural': True}]


def solve(natural=False):
    return '4' if natural else '3'


def check(natural=False):
    def member(k):
        return k >= 0 or not natural
    K = [k for k in range(-9, 10) if member(k)]
    t = (all(member(a + b) for a in K for b in K), member(0) and all(a + 0 == a for a in K),
         any(not member(-a) for a in K), member(-1))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
