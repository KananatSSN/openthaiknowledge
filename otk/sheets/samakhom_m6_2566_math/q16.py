"""ข้อ 16 — the first is (x − 1)²(x − 3); the second changes sign between 0 and 1 and between 3 and 4: four positive numbers.

``p`` and ``q`` hold the coefficients. ``solve`` uses Sturm's rule on the product; ``check`` finds all roots together."""
from fractions import Fraction

PARAMS = {'p': (1, -5, 7, -3), 'q': (1, -3, -1, 1)}
ANSWER = 4
VARIANTS = [{'q': (1, -4, 3, 2)}, {'q': (1, 1, 1, 1)}, {'p': (1, 0, -7, 6), 'q': (1, -6, 11, -6)}]


def solve(p, q):
    f = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            f[i + j] += a * b
    n = len(f) - 1
    chain = [f, [c * (n - i) for i, c in enumerate(f[:-1])]]
    while True:
        r, d = chain[-2][:], chain[-1]
        while len(r) >= len(d):
            k = r[0] / d[0]
            r = [x - k * y for x, y in zip(r, d + [0] * (len(r) - len(d)))][1:]
        while r and r[0] == 0:
            r = r[1:]
        if not r:
            break
        chain.append([-x for x in r])

    def changes(values):
        values = [v for v in values if v]
        return sum(a * b < 0 for a, b in zip(values, values[1:]))
    return changes([c[-1] for c in chain]) - changes([c[0] for c in chain])       # at 0 and far to the right


def check(p, q):
    seen = set()
    for f in (p, q):
        n = len(f) - 1
        Z = [complex(0.4, 0.9) ** k * 2 for k in range(n)]
        for _ in range(3000):
            for i in range(n):
                v, d = 0, 1
                for c in f:
                    v = v * Z[i] + c
                for j in range(n):
                    if j != i:
                        d *= Z[i] - Z[j]
                if d:
                    Z[i] -= v / d
        seen |= {round(z.real, 3) for z in Z if abs(z.imag) < 1e-4 and z.real > 1e-3}
    return len(seen)
