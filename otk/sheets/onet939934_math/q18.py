"""ข้อ 18 — Pornthep is 20 km ahead at 13:30 and Suthee gains 15 km an hour: 80 minutes, 14:50.

``check`` moves both cars minute by minute."""
PARAMS = {'v': 55}
ANSWER = '14:50'
VARIANTS = [{'v': 60}]                          # 60 minutes


def solve(v=55):
    t = 13 * 60 + 30 + 20 * 60 // (v - 40)
    return f'{t // 60}:{t % 60:02d}'


def check(v=55):
    first, second, t = 0, 0, 0
    while t <= 30 or second < first:
        t += 1
        first = 40 * t
        second = v * max(0, t - 30)
    return f'{13 + t // 60}:{t % 60:02d}'
