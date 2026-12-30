"""ข้อ 23 — C lies 4 to the right of A and 2 above.

``check`` reflects the strip twice for several places of G; n is the length 5."""
PARAMS = {'n': 5}
ANSWER = 20
VARIANTS = [{'n': 7}]


def solve(n=5):
    return (n - 1) ** 2 + 2 ** 2


def check(n=5):
    out = set()
    for g in (1, 1.5, 2):
        def fold(p, a):
            # reflection in the line through a that rises at 45°
            z = p - a
            return a + complex(z.imag, z.real)
        C, E, second = complex(n, 1), complex(g, 1), complex(g + 2, 1)
        G, F = complex(g, 0), complex(g + 1, 0)
        C, second, F = fold(C, G), fold(second, G), fold(F, G)
        assert F == E and second - F == 1 + 1j
        out.add(abs(fold(C, F)) ** 2)
    return round(out.pop(), 9) if len(out) == 1 else None

