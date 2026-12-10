"""ข้อ 39 — ∇f ของ x²y − yz³ + z ที่ (1, −2, 0): ⟨2xy, x² − z³, −3yz² + 1⟩ = ⟨−4, 1, 1⟩. ``check``: central differences."""

PARAMS = {"p": (1.0, -2.0, 0.0)}
ANSWER = (-4.0, 1.0, 1.0)
VARIANTS = [{"p": (1.0, 1.0, 1.0)}, {"p": (2.0, 0.0, -1.0)}, {"p": (-1.0, 3.0, 0.5)}]
TOL = 1e-6


def _f(x, y, z):
    return x * x * y - y * z ** 3 + z


def solve(p=(1.0, -2.0, 0.0)):
    x, y, z = p
    return (2 * x * y, x * x - z ** 3, -3 * y * z * z + 1)


def check(p=(1.0, -2.0, 0.0)):
    h = 1e-5
    out = []
    for i in range(3):
        up, dn = list(p), list(p)
        up[i] += h
        dn[i] -= h
        out.append((_f(*up) - _f(*dn)) / (2 * h))
    return tuple(out)
