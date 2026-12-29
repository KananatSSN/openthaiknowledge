"""ข้อ 22 — f = ±(x + 3): at −3 both sides give 0, at 3 they give −6 and 6.

``check`` compares values on both sides."""
PARAMS = {'bars': True}
ANSWER = '1'
VARIANTS = [{'bars': False}]


def solve(bars=True):
    return '1' if bars else '2'


def check(bars=True):
    def lim(p):
        v = [((abs(x * x - 9) if bars else x * x - 9) / (x - 3)) for x in (p - 1e-7, p + 1e-7)]
        return round(sum(v) / 2, 3) + 0 if abs(v[0] - v[1]) < 1e-3 else None
    got = lim(-3), lim(3)
    return ', '.join(str(i) for i, o in enumerate(((0, None), (0, 6), (0, -6), (None, 0)), 1) if o == got)
