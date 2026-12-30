"""ข้อ 5 — 60 minutes before ten. The answer is the option number.

``check`` lets the morning run from every option; w is the way in minutes."""
PARAMS = {'w': 25}
ANSWER = 2
VARIANTS = [{'w': 45}]


def solve(w=25):
    return ('08:40', '09:00', '09:35', '09:40', '09:45').index(f'{(600 - 20 - 15 - w) // 60:02d}:{(600 - 20 - 15 - w) % 60:02d}') + 1


def check(w=25):
    in_time = []
    for k, (h, m) in enumerate(((8, 40), (9, 0), (9, 35), (9, 40), (9, 45)), 1):
        for step in (20, 15, w):
            m += step
            h, m = h + m // 60, m % 60
        if (h, m) <= (10, 0):
            in_time.append(k)
    return max(in_time)

