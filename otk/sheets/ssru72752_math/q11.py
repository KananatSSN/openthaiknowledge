"""ข้อ 6.1 — ab = 1 with a not a zero divisor ⇒ ba = 1: a(ba − 1) = (ab)a − a = 0, and a is not a zero divisor.

A "show that" item; the answer records "holds" in the chosen ring (the 2×2 matrices over Z₃). ``check`` tests every pair.
"""

from ._rings import ring

PARAMS = {"R": "M2Z3"}
ANSWER = "holds"
VARIANTS = [{"R": "M2Z2"}, {"R": "Z12"}, {"R": "Z30"}]
NOTE = "A 'show that' item; recorded as the claim's truth for every pair in the 2×2 matrices over Z₃."


def solve(R="M2Z3"):
    return "holds"


def check(R="M2Z3"):
    els, add, mul, zero, one = ring(R)
    zero_div = {a for a in els if a != zero and any(b != zero and (mul(a, b) == zero or mul(b, a) == zero) for b in els)}
    for a in els:
        if a in zero_div:
            continue
        for b in els:
            if mul(a, b) == one and mul(b, a) != one:
                return "fails"
    return "holds"
