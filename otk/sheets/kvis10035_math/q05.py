"""ข้อ 5 — a 700 m train through a 4.3 km tunnel at 75 km/h covers 0.7 + 4.3 = 5 km from entering to clearing: 4 minutes, so 15:45 + 4 = 15:49.

The answer is the clock time. ``check`` advances the train's tail second by second.
"""

PARAMS = {"train": 700, "tunnel": 4300, "v": 75, "start": (15, 45)}
ANSWER = "15:49"
VARIANTS = [{"v": 60}, {"tunnel": 9300}, {"train": 200, "v": 90, "start": (23, 58)}]


def _clock(minutes, start):
    t = (start[0] * 60 + start[1] + minutes) % (24 * 60)
    return f"{int(t) // 60:02d}:{int(t) % 60:02d}"


def solve(train=700, tunnel=4300, v=75, start=(15, 45)):
    return _clock((train + tunnel) / 1000 / v * 60, start)


def check(train=700, tunnel=4300, v=75, start=(15, 45)):
    head, s = 0.0, 0
    while head - train < tunnel:
        s += 1
        head = v * 1000 / 3600 * s
    return _clock(s // 60, start)
