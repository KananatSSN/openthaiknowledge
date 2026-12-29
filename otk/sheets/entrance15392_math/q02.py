"""ข้อ 2 — i³ − i = −2i ≠ 0, so 4 is false; z = 1 settles 1 and 3, and z⁴ = 1 settles 2.

``check`` tests all four numbers."""
PARAMS = {'n': 36}
ANSWER = '4'
VARIANTS = [{'n': 34}]


def solve(n=36):
    return '4' if n % 4 == 0 else '2, 4'


def check(n=36):
    def power(z, k):
        p = 1
        for _ in range(k):
            p *= z
        return p
    U = (1, -1, 1j, -1j)
    t = (any(power(z, 2) == 1 for z in U), all(power(z, n) == 1 for z in U),
         any(1 / z == complex(z).conjugate() for z in U), all(power(z, 3) - z == 0 for z in U))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
