"""ข้อ 4 — The sum of the equations is 3 log(ITMC) = 9, so ITMC = 1000.

``check`` picks log C freely and solves for the others; r is the right side 4."""
PARAMS = {'r': 4}
ANSWER = 1000
VARIANTS = [{'r': 1}]


def solve(r=4):
    return 10 ** ((2 + 3 + r) // 3)


def check(r=4):
    values = set()
    for c in (0, 1, -2.5):
        # 2i + c + m = 2, 2m + c + t = 3, 2t + i + c = r
        p, q, s = 2 - c, 3 - c, r - c
        # m = p − 2i, t = q − 2m = q − 2p + 4i, 2(q − 2p + 4i) + i = s
        i = (s - 2 * q + 4 * p) / 9
        m = p - 2 * i
        t = q - 2 * m
        values.add(round(10 ** (i + t + m + c), 6))
    assert len(values) == 1
    return values.pop()
