"""ข้อ 9 — z = 3 + 4i, not −3 − 4i; (3 − 4i)/(1 + i) = (−1 − 7i)/2.

``check`` tries whole numbers."""
PARAMS = {'m2': 20}                             # |z − 1|²
ANSWER = -4
VARIANTS = [{'m2': 32}]


def solve(m2=20):
    s = 1 if m2 == 20 else -1                   # 4 + 16, or 16 + 16
    return -4 * s


def check(m2=20):
    for x in range(-9, 10):
        for y in range(-9, 10):
            if complex(x, y) ** 2 == -7 + 24j and (x - 1) ** 2 + y * y == m2:
                w = complex(x, -y) / (1 + 1j)
                return w.real + w.imag
