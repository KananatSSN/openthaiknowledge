"""ข้อ 34 — 16r(1 − r) = 4 gives r = 1/2 and 8 + 4 + 2 = 14; the options are 16, 10 and 14.

``check`` searches for r and adds the options up."""
PARAMS = {'S': 16}                              # the second term is S/4
ANSWER = '3'
VARIANTS = [{'S': 36}]


def solve(S=16):
    return {16: '1', 10: '2', 14: '3'}.get(S / 2 + S / 4 + S / 8, '4')


def check(S=16):
    r = min((k / 1000 for k in range(1, 1000)), key=lambda r: abs(S * (1 - r) * r - S / 4))
    a = S * (1 - r)
    v = a + a * r + a * r * r
    opts = (17 - 1, sum(k - 1 for k in range(1, 6)), sum(k * k - 4 for k in range(1, 5)))
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if abs(o - v) < 1e-9) or '4'
