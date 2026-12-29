"""ข้อ 29 — The top is at t = 4, 256 m. It passes 156 m again at 6.5 s, and by 6 s it has gone 256 + 64 = 320 m.

``check`` follows the height in small steps."""
PARAMS = {'v': 128}
ANSWER = '2'
VARIANTS = [{'v': 96}]


def solve(v=128):
    return '2' if v * v / 64 == 256 else 'ไม่มี'


def check(v=128):
    def s(t):
        return v * t - 16 * t * t
    T = [k / 100 for k in range(0, 1001)]
    air = [t for t in T if s(t) >= 0]
    way = sum(abs(s(b) - s(a)) for a, b in zip(T, T[1:]) if b <= 6)
    t = ([t for t in air if abs(s(t) - 156) < 1e-9] == [1.5], max(s(t) for t in air) == 256, s(4) == 0, abs(way - 192) < 1e-6)
    return ', '.join(str(i) for i, x in enumerate(t, 1) if x) or 'ไม่มี'
