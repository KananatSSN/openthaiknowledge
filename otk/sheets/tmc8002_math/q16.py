"""ข้อ 16 — u × (u × v) = −|u|²v when u ⟂ v, so four products give |u|⁴v = 16 MC. The answer is the factor of MC.

``check`` multiplies vectors with the given lengths; L is |IT|."""
PARAMS = {'L': 2}
ANSWER = 16
VARIANTS = [{'L': 3}]


def solve(L=2):
    return L ** 4


def check(L=2):
    def cross(p, q):
        return p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]
    u, v = (0, 0, L), (3, 4, 0)
    w = v
    for _ in range(4):
        w = cross(u, w)
    k = w[0] / v[0]
    assert w == (k * v[0], k * v[1], 0)
    return k
