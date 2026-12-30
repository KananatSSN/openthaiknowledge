"""ข้อ 93 — Pairs u ± vi, m ± ni with u + m = 5 and (u² + v²)(m² + n²) = 130: {1 ± i, 4 ± 7i} gives 229, {3 ± i, 2 ± 3i} gives 165.

``check`` searches the roots; N is the constant term."""
PARAMS = {'N': 130}
ANSWER = (165, 229)
VARIANTS = [{'N': 65}]


def solve(N=130):
    out = set()
    for p in range(1, N + 1):
        if N % p == 0:
            q = N // p
            # x² − 2ux + p and x² − 2(5 − u)x + q with p − u² and q − (5 − u)² positive squares
            for u in range(-12, 18):
                m = 5 - u
                if all(d > 0 and round(d ** 0.5) ** 2 == d for d in (p - u * u, q - m * m)):
                    b, c = p + q + 4 * u * m, -2 * (u * q + m * p)
                    out.add(b - c)
    return tuple(sorted(out))


def check(N=130):
    out, r = set(), range(-12, 13)
    for u in r:
        for v in range(1, 13):
            for n in range(1, 13):
                z, w = complex(u, v), complex(5 - u, n)
                roots = (z, z.conjugate(), w, w.conjugate())
                poly = [1]
                for t in roots:
                    poly = [a - t * b for a, b in zip(poly + [0], [0] + poly)]
                if abs(poly[4] - N) < 1e-6:
                    assert abs(poly[1] + 10) < 1e-6
                    out.add(round((poly[2] - poly[3]).real))
    return tuple(sorted(out))
