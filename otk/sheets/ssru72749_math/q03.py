"""ข้อ 3 — (1) f = (1 2 3 ↦ 3 2 1) has f∘f = identity, not (1 3 2)… false; (2) (1 + √2)(1 − √2) = −1: false; (3) a ∗ b = 2ab in Z₃: 2 ∗ b = 4b = b,
so 2 is the identity: true; (4) 0 has no inverse: false; (5) 0·b = 0·c: false.

``solve`` reasons as above; ``check`` computes each claim directly. The answer is the tuple of true options. (k is the multiplier in
a ∗ b = kab on Z₃; the identity is k⁻¹.)
"""

import math

PARAMS = {"k": 2}
ANSWER = (3,)
VARIANTS = [{"k": 1}, {"k": 0}, {"k": 4}]


def solve(k=2):
    ident_is_2 = k % 3 != 0 and (k * 2) % 3 == 1
    return tuple(i for i, v in {1: False, 2: False, 3: ident_is_2, 4: False, 5: False}.items() if v)


def check(k=2):
    f = {1: 3, 2: 2, 3: 1}
    ff = tuple(f[f[i]] for i in (1, 2, 3))
    stmts = {
        1: ff == (1, 3, 2),
        2: abs((1 + math.sqrt(2)) * (1 - math.sqrt(2)) - 1) < 1e-12,
        3: all(k * 2 * b % 3 == b for b in range(3)),
        4: all(any(abs(a * b - 1) < 1e-12 for b in (1 / a if a else 0.0,)) for a in (-2.0, 0.0, 3.0)),
        5: all(b == c for a in (0, 1, 2) for b in (0, 1) for c in (0, 1) if a * b == a * c),
    }
    return tuple(i for i, v in stmts.items() if v)
