"""ข้อ 5 — (1) deg(pq) = deg p + deg q fails over rings with zero divisors ((2x)(3x) = 0 in Z₆[x]); (2) degree 0 means a nonzero constant:
true; (3) 6x + 6 = 6(x + 1) with 6 a non-unit of Z: reducible, true; (4) x² + 1 = (x − 2)(x − 3) over Z₅: the quotient is not a field;
(5) Z₁₀ is not a field, so ⟨x² + 1⟩ is not maximal in Z₁₀[x].

``solve`` reads the facts; ``check`` computes each claim (polynomial products in Z₆[x], roots of x² + 1 mod 5, zero divisors in Z₁₀).
The answer is the tuple of true options.
"""

PARAMS = {"k": 6}
ANSWER = (2, 3)
VARIANTS = [{"k": 1}, {"k": 2}, {"k": -1}]
NOTE = "Options (2) and (3) are both true, as the transcriber noted; the key marks only (3). Recorded as (2) and (3)."


def solve(k=6):
    """k is the content in option 3 (kx + k reducible iff k is not a unit of Z)."""
    return (2,) + ((3,) if abs(k) > 1 else ())


def check(k=6):
    z6 = ((2 * 3) % 6 == 0)                             # leading coefficients 2, 3 multiply to 0 in Z₆
    roots5 = [r for r in range(5) if (r * r + 1) % 5 == 0]
    zero_div10 = any(a * b % 10 == 0 for a in range(1, 10) for b in range(1, 10))
    stmts = {
        1: not z6,
        2: True,                                          # deg p = 0 ⇔ p is a nonzero constant a ∈ R
        3: abs(k) > 1,
        4: not roots5,
        5: not zero_div10,
    }
    return tuple(i for i, v in stmts.items() if v)
