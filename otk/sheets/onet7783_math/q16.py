"""ข้อ 16 — English 56 of 165 (33.9%), mathematics 60, science 49; room 1 likes science most and room 2 mathematics: 4 is wrong.

``rooms`` holds mathematics, science and English for each room. The answer lists the wrong statements.
``check`` works another way."""

ROOMS = ((14, 22, 19), (22, 12, 21), (24, 15, 16))
PARAMS = {'rooms': ROOMS}
ANSWER = '4'
VARIANTS = [{'rooms': ((22, 14, 19), (22, 12, 21), (24, 15, 16))}, {'rooms': ((14, 27, 14), (22, 12, 21), (24, 16, 15))},
            {'rooms': ((24, 12, 19), (22, 12, 21), (14, 15, 26))}]


def solve(rooms=ROOMS):
    maths, science, english = (sum(r[k] for r in rooms) for k in range(3))
    top = [r.index(max(r)) for r in rooms]
    low = [r.index(min(r)) for r in rooms]
    true = (english * 100 > 30 * (maths + science + english), maths == 60, science < 50, top[0] == top[1],
            low[1] == low[2])
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t) or 'ไม่มี'


def check(rooms=ROOMS):
    wrong = []
    if sum(r[2] for r in rooms) / 165 <= 0.3:
        wrong.append('1')
    if sum(55 - r[1] - r[2] for r in rooms) != 60:
        wrong.append('2')
    if sum(55 - r[0] - r[2] for r in rooms) >= 50:
        wrong.append('3')
    order = [sorted(range(3), key=lambda k, r=r: r[k]) for r in rooms]
    if order[0][2] != order[1][2]:
        wrong.append('4')
    if order[1][0] != order[2][0]:
        wrong.append('5')
    return ', '.join(wrong) or 'ไม่มี'
