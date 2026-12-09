"""ข้อ 18.2 — in Z₅[x]/⟨x² + c⟩ (c = 2): x·x = −c, so x⁻¹ = (−c)⁻¹x = 3⁻¹x = 2x.

The answer is (a, b) for the inverse a + bx. ``solve`` uses x⁻¹ = (−c)⁻¹x; ``check`` searches the quotient.
"""

PARAMS = {"c": 2}
ANSWER = (0, 2)
VARIANTS = [{"c": 3}, {"c": 1}, {"c": 4}]


def solve(c=2):
    return (0, pow(-c % 5, -1, 5))


def check(c=2):
    for a in range(5):
        for b in range(5):
            if ((0 * a - c * 1 * b) % 5, (0 * b + 1 * a) % 5) == (1, 0):
                return (a, b)
    return None
