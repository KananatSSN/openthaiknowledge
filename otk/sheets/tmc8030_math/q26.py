"""ข้อ 26 — x − 1 = ∛3 (x + 1) gives x = (1 + ∛3)/(1 − ∛3) = −2 − ∛3 − ∛9, so |−2 − 3 − 9| = 14.

``check`` finds x by bisection and searches the numbers; k is the 3."""
PARAMS = {'k': 3}
ANSWER = 14
VARIANTS = [{'k': 2}]


def solve(k=3):
    # (1 + t)(1 + t + t²)/(1 − k) = −(k + 1 + 2t + 2t²)/(k − 1)
    d = k - 1
    a, b, c = (k + 1) // d, 8 * k // d ** 3, 8 * k * k // d ** 3
    return a + b + c


def check(k=3):
    lo, hi = -100.0, -1.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if (x - 1) ** 3 - k * (x + 1) ** 3 > 0 else (lo, x)
    found = set()
    for a in range(-6, 7):
        for b in range(-40, 41):
            t = abs(b) ** (1 / 3) * (1 if b > 0 else -1)
            c = round((lo - a - t) ** 3)
            if b and c and abs(c) <= 40 and round(abs(b) ** (1 / 3)) ** 3 != abs(b) and abs((lo - a - t) ** 3 - c) < 1e-9:
                found.add(abs(a + b + c))
    assert len(found) == 1
    return found.pop()
