"""ข้อ 16 — even numbers go to different even squares and odd ones stay, so no two meet; nothing goes to 2.

``check`` goes through the first numbers."""
PARAMS = {'power': 2}
ANSWER = 'ก'
VARIANTS = [{'power': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(power=2):
    return _label(True, power == 1)


def check(power=2):
    f = [n ** power if n % 2 == 0 else n for n in range(1, 2001)]
    return _label(len(set(f)) == len(f), set(range(1, 101)) <= set(f))
