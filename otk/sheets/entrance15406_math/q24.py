"""ข้อ 24 — 4x² − 13x + 3 = (4x − 1)(x − 3) < 0 between ¼ and 3.

``check`` compares the options on eighths."""
PARAMS = {'r': 1}
ANSWER = '2'
VARIANTS = [{'r': -5}]


def solve(r=1):
    d = 169 - 16 * (4 - r)
    a, b = (13 - d ** 0.5) / 8, (13 + d ** 0.5) / 8
    return {(1, 3): '1', (0.25, 3): '2'}.get((a, b), '5')


def check(r=1):
    G = [k / 8 for k in range(-40, 41)]
    S = [x for x in G if 4 * x * x - 13 * x + 4 < r]
    t = (lambda x: 1 < x < 3, lambda x: 0.25 < x < 3, lambda x: x in (0.25, 3), lambda x: x in (1, 3))
    return ', '.join(str(i) for i, f in enumerate(t, 1) if [x for x in G if f(x)] == S) or '5'
