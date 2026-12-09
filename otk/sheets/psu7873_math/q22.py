"""ข้อ 22 — P(i) = (2 − a)i must vanish, so a = 2 and P(1) = 1 − 2 + 4 − 2 + 3 = 4.

The answer is P(1). ``coefs`` are x⁴, x³, x², (−a), 1 with a unknown. ``check`` divides by x² + 1 for each candidate a."""

PARAMS = {'c': (1, -2, 4, 3)}
ANSWER = 4
VARIANTS = [{'c': (1, -2, 5, 4)}, {'c': (1, 3, 4, 3)}, {'c': (2, -4, 4, 2)}]
NOTE = 'Variants keep x⁴ − x² + 1 terms balanced so x² + 1 can divide.'


def solve(c=(1, -2, 4, 3)):
    c4, c3, c2, c0 = c
    # P(i) = c4 − c3·i − c2 − a·i + c0 = 0
    assert c4 - c2 + c0 == 0
    a = -c3
    return c4 + c3 + c2 - a + c0


def check(c=(1, -2, 4, 3)):
    import numpy as np
    c4, c3, c2, c0 = c
    for a in range(-50, 51):
        q, r = np.polydiv([c4, c3, c2, -a, c0], [1, 0, 1])
        if np.allclose(r, 0):
            return int(round(np.polyval([c4, c3, c2, -a, c0], 1)))
    return None
