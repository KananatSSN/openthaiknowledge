"""ข้อ 10 — in Z₁₂/⟨6⟩, (⟨6⟩ + 2)⁻¹ = ⟨6⟩ − 2 = ⟨6⟩ + 4: option (4).

The answer is the option. ``solve`` uses −x mod gcd(n, k) (ssru72747 ข้อ 10); ``check`` adds each option's coset to ⟨6⟩ + x.
"""

from otk.sheets.ssru72747_math.q10 import solve as _inverse

PARAMS = {"x": 2}
ANSWER = 4
VARIANTS = [{"x": 1}, {"x": 5}, {"x": 3}]


def solve(x=2):
    r = _inverse(12, 6, x)
    return next(k for k in range(1, 6) if (k - r) % 6 == 0)


def check(x=2):
    H = {0, 6}
    for k in range(1, 6):
        if {(h + x + k) % 12 for h in H} == H:
            return k
    return None
