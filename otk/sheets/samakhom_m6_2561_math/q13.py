"""ข้อ 13 — w(|z|² + 1) = z(|w|² + 1) puts z on the ray of w, and then z = w/|w|²: z̄w = 1 and Re z/Re w = |z|². Both are false.

``p`` is the −1 claimed for z̄w and ``e`` the power −2 of |z| in (2). The answer is ((1), (2)). ``check`` finds z for several w."""
PARAMS = {'p': -1, 'e': -2}
ANSWER = (False, False)
VARIANTS = [{'p': 1}, {'e': 2}, {'p': 1, 'e': 2}]


def solve(p, e):
    return p == 1, e == 2


def check(p, e):
    one = two = True
    for w in (2 + 1j, 0.3 - 0.4j, -1.5 + 0.2j):
        g = lambda t: abs(t * w) ** 2 + 1 - t * (abs(w) ** 2 + 1)      # z = tw
        ts = [0.00037 + k / 200 for k in range(3000)]
        for a, b in zip(ts, ts[1:]):
            if g(a) * g(b) < 0:
                for _ in range(80):
                    m = (a + b) / 2
                    a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
                if abs(a - 1) > 1e-6:
                    z = a * w
                    assert abs(abs(z) ** 2 * w - abs(w) ** 2 * z - z + w) < 1e-9
                    one &= abs(z.conjugate() * w - p) < 1e-6
                    two &= abs(z.real / w.real - abs(z) ** e) < 1e-6
    return one, two
