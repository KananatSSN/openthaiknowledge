"""ข้อ 12 — (z − 2)(z̄ + 2) has the real part |z|² − 4 = 0, so |z|³ = 8.

``check`` takes z = 2(1 + ti)/(1 − ti) for several t and measures |z|; k is the number 2."""
PARAMS = {'k': 2}
ANSWER = 8
VARIANTS = [{'k': 3}]


def solve(k=2):
    return k ** 3


def check(k=2):
    values = set()
    for t in (0.3, 1, -2.5, 7):
        z = k * (1 + t * 1j) / (1 - t * 1j)               # (z − k)/(z + k) = ti
        assert abs((z - k) / (z + k) - t * 1j) < 1e-12
        values.add(round(abs(z) ** 3, 8))
    assert len(values) == 1
    return values.pop()
