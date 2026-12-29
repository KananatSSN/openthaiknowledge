"""ข้อ 18 — the six roots are 2 cis(30° + 60°k), none of them real.

``check`` raises every listed number to the sixth power."""
PARAMS = {'n': -64}
ANSWER = '4'
VARIANTS = [{'n': 64}]


def solve(n=-64):
    return '4' if n < 0 else '2'                # 64 has ±2 too, so four are not real


def check(n=-64):
    r = 3 ** 0.5
    p, q = {complex(r, 1), complex(r, -1)}, {complex(-r, 1), complex(-r, -1)}
    s, t, u = {complex(1, r), complex(1, -r)}, {complex(-1, r), complex(-1, -r)}, {2j, -2j}
    total = 6 if n < 0 else 4                   # the roots that are not real
    options = (p | u, s | t, s | t | u, p | q | u)
    return ', '.join(str(i) for i, o in enumerate(options, 1) if len(o) == total and all(abs(z ** 6 - n) < 1e-6 for z in o))
