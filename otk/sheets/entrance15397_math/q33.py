"""ข้อ 33 — The acceleration 2t − 4 is 0 at t = 2: v = 6 and s = 8/3 − 8 + 20 + 4/3 = 16.

``check`` finds the least speed and adds up the distance."""
PARAMS = {'s0': 4}                              # the distance at t = 0 is s0/3
ANSWER = '1'
VARIANTS = [{'s0': 0}]


def _pick(v, s):
    opts = ((6, 16), (6, 8), (16, 6), (6, 44 / 3))
    return ', '.join(str(i) for i, (p, q) in enumerate(opts, 1) if abs(v - p) + abs(s - q) < 1e-6)


def solve(s0=4):
    return _pick(4 - 8 + 10, 8 / 3 - 8 + 20 + s0 / 3)


def check(s0=4):
    def v(t):
        return t * t - 4 * t + 10
    t = min((k / 100 for k in range(1001)), key=v)
    n = 200
    h = t / n
    return _pick(v(t), s0 / 3 + sum(v(k * h) + 4 * v((k + 0.5) * h) + v((k + 1) * h) for k in range(n)) * h / 6)
