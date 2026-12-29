"""ข้อ 15 — w = z² satisfies w² − w + 16 = 0, whose two conjugate roots have |w|² = 16, so |z| = 2.

``check`` finds the four roots by iteration."""
PARAMS = {'c': 16}
ANSWER = 2
VARIANTS = [{'c': 81}]


def solve(c=16):
    return c ** 0.25


def check(c=16):
    z = [2 * (0.4 + 0.9j) ** k for k in range(4)]        # Durand–Kerner
    for _ in range(300):
        for i in range(4):
            d = 1
            for j in range(4):
                if j != i:
                    d *= z[i] - z[j]
            w = z[i]
            z[i] = w - (w ** 4 - w * w + c) / d
    m = {round(abs(w), 9) for w in z}
    return m.pop() if len(m) == 1 else None
