"""ข้อ 11 — 6:00, 6:15, 6:30, 6:45, 7:00, 7:15 and 7:30.

``check`` searches backwards from the last clocks; t lists the times of the third and fourth row."""
PARAMS = {'t': ('9:30 8:15 7:00 7:15 10:00', '7:40 7:45 8:00 7:30 7:20')}
ANSWER = 4
VARIANTS = [{'t': ('9:30 8:15 7:00 7:20 10:00', '7:30 7:45 7:15 7:40 7:20')}]


def solve(t=('9:30 8:15 7:00 7:15 10:00', '7:40 7:45 8:00 7:30 7:20')):
    rows = [r.split() for r in ('6:00 6:15 6:10 8:15 8:30', '7:15 6:30 6:45 8:00 7:40') + t]
    at, minute = {(0, 0)}, 360
    last = at
    while at:
        last, minute = at, minute + 15
        clock = f'{minute // 60}:{minute % 60:02d}'
        at = {(a + c, b + d) for a, b in at for c, d in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= a + c < 4 and 0 <= b + d < 5 and rows[a + c][b + d] == clock}
    (r, c), = last
    return c + 1 if r == 3 else None


def check(t=('9:30 8:15 7:00 7:15 10:00', '7:40 7:45 8:00 7:30 7:20')):
    rows = [r.split() for r in ('6:00 6:15 6:10 8:15 8:30', '7:15 6:30 6:45 8:00 7:40') + t]
    value = {(r, c): int(x[:-3]) * 60 + int(x[-2:]) for r, row in enumerate(rows) for c, x in enumerate(row)}
    fit = []
    for c in range(5):
        place = (3, c)
        while place and value[place] > 360:
            r, k = place
            place = next((p for p in ((r - 1, k), (r, k - 1), (r, k + 1), (r + 1, k)) if value.get(p) == value[r, k] - 15), None)
        if place == (0, 0):
            fit.append(c + 1)
    return fit[0] if len(fit) == 1 else None

