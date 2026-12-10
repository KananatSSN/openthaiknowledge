"""ข้อ 2.1 — 3 | a(2a² + 7): by the division algorithm a ≡ 0, 1, 2 (mod 3), and 2a² + 7 ≡ 0 when a ≢ 0 (2 + 7 = 9, 8 + 7 = 15).

A proof item; the answer records the residues r mod 3 for which 3 ∤ r(2r² + 7) (none). ``check`` tests every a in −300…300.
"""

PARAMS = {"c": 7}
ANSWER = ()
VARIANTS = [{"c": 1}, {"c": 4}, {"c": 10}]
NOTE = "A proof; recorded as the residues mod 3 that would break the claim (none)."


def solve(c=7):
    return tuple(r for r in range(3) if r * (2 * r * r + c) % 3)


def check(c=7):
    return tuple(sorted({a % 3 for a in range(-300, 301) if a * (2 * a * a + c) % 3}))
