"""ข้อ 32 — (x² + 5)(x² − 2) = 0: ±√2 and ±√5 i; no real root is past 2.

``check`` finds the roots along both axes by halving."""
PARAMS = {'c': 10}
ANSWER = '2'
VARIANTS = [{'c': 4}]


def _pick(real, imag):
    truth = (abs(real - round(real)) > 1e-6, real > 2 + 1e-9,
             any(1 - 1e-9 <= r < 2 - 1e-9 for r in (real, imag)), any(2 - 1e-9 <= r < 3 - 1e-9 for r in (real, imag)))
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t)


def solve(c=10):
    b = (-3 + (9 + 4 * c) ** 0.5) / 2
    return _pick(b ** 0.5, (b + 3) ** 0.5)


def check(c=10):
    def root(unit, start):
        lo, hi = start, 50.0
        for _ in range(100):
            m = (lo + hi) / 2
            z = m * unit
            lo, hi = (m, hi) if (z ** 4 + 3 * z ** 2 - c).real < 0 else (lo, m)
        return lo
    return _pick(root(1, 0.0), root(1j, 1.3))   # x⁴ − 3x² − c rises from √1.5 on
