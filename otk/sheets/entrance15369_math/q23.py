"""ข้อ 23 — z² has modulus √2 for all four, so |z| = 2^(1/4) and the sum is 4 · 2^(1/4).

``check`` finds the four roots one after another."""
PARAMS = {'c': 2}
ANSWER = 4.756828460010884
VARIANTS = [{'c': 1}, {'c': 5}]


def solve(c=2):
    return 4 * c ** 0.25


def check(c=2):
    roots = [1 + 0j, 0.4 + 0.9j, -0.65 + 0.72j, 0.3 - 0.9j]     # all four at once, each corrected by the others
    for _ in range(500):
        for i, z in enumerate(roots):
            q = 1
            for j, w in enumerate(roots):
                if i != j:
                    q *= z - w
            roots[i] = z - (z ** 4 + z ** 2 + c) / q
    assert all(abs(z ** 4 + z ** 2 + c) < 1e-9 for z in roots)
    return sum(map(abs, roots))
