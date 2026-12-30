"""ข้อ 91 — 2ᵃ3ᵇ = 24ᶜ gives a = 3c and b = c, so c³ = 4c, c = 2: 6 + 2 + 2 = 10.

``check`` searches the integers; k is the power 3 in (II)."""
PARAMS = {'k': 3}
ANSWER = 10
VARIANTS = [{'k': 2}]


def solve(k=3):
    # c^(k − 1) = 4
    return 5 * round(4 ** (1 / (k - 1)))


def check(k=3):
    found = [a + b + c for c in range(2, 7) for a in range(1, 40) for b in range(1, 40)
             if 2 ** a * 3 ** b == 24 ** c and c ** k == a + b]
    assert len(found) == 1
    return found[0]
