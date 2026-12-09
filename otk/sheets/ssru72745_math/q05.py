"""ข้อ 5 — (1) (0, 1) + (0, 3) = (0, 0) in Z₂ × Z₄: true; (2) [Z₆ × Z₈ : ⟨(0, 2)⟩] = 48/4 = 12: true; (3) ∘(cis π/6) = 12: true;
(4) Z₆ × Z₈ cyclic: false (gcd(6, 8) = 2); (5) 3^E = 1 in Z₈* (E = 2568): true, since 3² = 1 and E is even.

``solve`` uses the formulas (orders from gcds, the cyclic criterion, 3² ≡ 1); ``check`` works by brute force (element orders by
iteration, complex powers, pow). The answer is the tuple of false options.
"""

import cmath
import math

PARAMS = {"E": 2568}
ANSWER = (4,)
VARIANTS = [{"E": 2567}, {"E": 1}, {"E": 10}]


def solve(E=2568):
    stmts = {
        1: (0 + 0) % 2 == 0 and (1 + 3) % 4 == 0,
        2: 48 // (8 // math.gcd(2, 8)) == 12,
        3: 12 == 2 * math.pi / (math.pi / 6),
        4: math.gcd(6, 8) == 1,
        5: E % 2 == 0,
    }
    return tuple(k for k, v in stmts.items() if not v)


def check(E=2568):
    def add_order(x, y, m, n):
        k, (a, b) = 1, (x % m, y % n)
        while (a, b) != (0, 0):
            a, b, k = (a + x) % m, (b + y) % n, k + 1
        return k

    z = complex(math.sqrt(3) / 2, 0.5)
    k, w = 1, z
    while abs(w - 1) > 1e-9:
        w, k = w * z, k + 1
    biggest = max(add_order(x, y, 6, 8) for x in range(6) for y in range(8))
    stmts = {
        1: ((0 + 0) % 2, (1 + 3) % 4) == (0, 0),
        2: 48 / add_order(0, 2, 6, 8) == 12,
        3: k == 12 and abs(cmath.phase(z) - math.pi / 6) < 1e-12,
        4: biggest == 48,
        5: pow(3, E, 8) == 1,
    }
    return tuple(i for i, v in stmts.items() if not v)
