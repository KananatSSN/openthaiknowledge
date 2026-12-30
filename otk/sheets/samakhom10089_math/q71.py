"""ข้อ 71 — 4a + b = 18 and 6a + b = 28 give a = 5, b = −2: s(6) = 180 − 12 + 1 = 169.

``check`` searches a and b with the definition of each speed; T is the final time."""
PARAMS = {'T': 6}
ANSWER = 169
VARIANTS = [{'T': 4}]


def solve(T=6):
    return 5 * T * T - 2 * T + 1


def check(T=6):
    def s(a, b, t):
        return a * t * t + b * t + 1
    # the speed at 2 of a quadratic is its mean speed from 1 to 3
    found = [(a, b) for a in range(-20, 21) for b in range(-60, 61)
             if s(a, b, 3) - s(a, b, 1) == 2 * 18 and s(a, b, 5) - s(a, b, 1) == 4 * 28]
    assert len(found) == 1
    return s(*found[0], T)
