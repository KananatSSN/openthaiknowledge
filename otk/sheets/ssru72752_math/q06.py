"""ข้อ 3.2 — ab = a and ba = b ⇒ a² = (ab)a = a(ba) = ab = a, so a⁴ = a.

A "show that" item; the answer records "holds" in the chosen ring (the 2×2 matrices over Z₂). ``check`` tests every pair a, b.
"""

from ._rings import ring

PARAMS = {"R": "M2Z2"}
ANSWER = "holds"
VARIANTS = [{"R": "M2Z3"}, {"R": "Z12"}, {"R": "Z30"}]
NOTE = "A 'show that' item; recorded as the claim's truth for every pair in the 2×2 matrices over Z₂."


def solve(R="M2Z2"):
    return "holds"


def check(R="M2Z2"):
    els, add, mul, zero, one = ring(R)
    for a in els:
        a4 = mul(mul(a, a), mul(a, a))
        for b in els:
            if mul(a, b) == a and mul(b, a) == b and a4 != a:
                return "fails"
    return "holds"
