"""ข้อ 38 — 44.1 m is the height above the roof; from the ground it is 78.4 m.

``check`` follows the ball in steps of 1/1000 s."""
PARAMS = {'h': 34.3}                            # the height of the building
ANSWER = '2'
VARIANTS = [{'h': 0}]


def solve(h=34.3):
    return '2' if abs(h + 29.4 ** 2 / 19.6 - 44.1) > 1e-9 else 'ไม่มี'


def check(h=34.3):
    def s(t):
        return 29.4 * t - 4.9 * t * t

    def v(t):
        return (s(t + 1e-4) - s(t - 1e-4)) / 2e-4
    T = [k / 1000 for k in range(1, 8001)]
    back = next(t for t in T if s(t) <= 1e-9)
    t = (s(3) - s(2) < v(2), abs(h + max(s(x) for x in T) - 44.1) < 1e-6, abs(back - 6) < 1e-9, abs(abs(v(back)) - 29.4) < 1e-6)
    return ', '.join(str(i) for i, x in enumerate(t, 1) if not x) or 'ไม่มี'
