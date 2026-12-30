"""ข้อ 23 — z² = w² means z = ±w, which gives |z| = |w|; (1, i) is in X only: Y ⊂ X.

``check`` compares the sets over whole Gaussian numbers; real = True takes real numbers only."""
PARAMS = {'real': False}
ANSWER = 'Y ⊂ X'
VARIANTS = [{'real': True}]


def solve(real=False):
    return 'X = Y' if real else 'Y ⊂ X'


def check(real=False):
    numbers = [(a, b) for a in range(-5, 6) for b in (range(1) if real else range(-5, 6))]
    X = {(z, w) for z in numbers for w in numbers if z[0] ** 2 + z[1] ** 2 == w[0] ** 2 + w[1] ** 2}
    Y = {(z, w) for z in numbers for w in numbers
         if (z[0] ** 2 - z[1] ** 2, 2 * z[0] * z[1]) == (w[0] ** 2 - w[1] ** 2, 2 * w[0] * w[1])}
    return 'X = Y' if X == Y else 'Y ⊂ X' if Y < X else 'X ⊂ Y' if X < Y else 'X ∩ Y = ∅'
