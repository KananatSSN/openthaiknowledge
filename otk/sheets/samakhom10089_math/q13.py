"""ข้อ 13 — (z + 1)³ = −1: z = −2 or −1/2 ± (√3/2)i; only −1/2 + (√3/2)i lies within 1 of i.

``check`` finds the roots by iteration; r is the radius."""
PARAMS = {'r': 1}
ANSWER = 1
VARIANTS = [{'r': 2}]


def solve(r=1):
    # squared distances from i: 5, 2 − √3, 2 + √3
    return sum(d < r * r for d in (5, 2 - 3 ** 0.5, 2 + 3 ** 0.5))


def check(r=1):
    roots = [complex(0.4, 0.9) ** k for k in range(3)]
    for _ in range(200):
        for i in range(3):
            z, rest = roots[i], 1
            for j in range(3):
                if j != i:
                    rest *= z - roots[j]
            roots[i] = z - (z ** 3 + 3 * z * z + 3 * z + 2) / rest
    assert all(abs(z ** 3 + 3 * z * z + 3 * z + 2) < 1e-9 for z in roots)
    return sum(abs(z - 1j) < r for z in roots)
