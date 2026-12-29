"""ข้อ 11 — z = a(1 − i), and iz is its conjugate; with −z, its conjugate and |z| the polynomial has 5 roots at least.

``check`` closes the roots under conjugation for several z on the line; the last given root is |z|·m."""
PARAMS = {'m': 1}
ANSWER = 5
VARIANTS = [{'m': 1j}]


def solve(m=1):
    # ±a ± ai are four roots; |z|·m adds itself and, when it is not real, its conjugate
    return 4 + (1 if complex(m).imag == 0 else 2)


def check(m=1):
    sizes = set()
    for a in (1, -2, 5):
        z = complex(a, -a)
        assert abs(abs(z + 1j) - abs(z - 1)) < 1e-12
        given = [z, 1j * z, -z, abs(z) * m]
        roots = {(round(w.real, 9) + 0.0, round(w.imag, 9) + 0.0) for v in given for w in (complex(v), complex(v).conjugate())}
        sizes.add(len(roots))
    assert len(sizes) == 1
    return sizes.pop()
